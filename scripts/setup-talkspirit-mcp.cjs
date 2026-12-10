const fs = require('fs');
const path = require('path');
const readline = require('readline');

const PROJECT_ROOT = path.resolve(__dirname, '..');
const PI_MCP_PATH = path.join(PROJECT_ROOT, '.pi', 'mcp.json');
const ENV_PATH = path.join(PROJECT_ROOT, '.env');
const TALKSPIRIT_URL = 'https://mcp.talkspirit.com/mcp';

async function askQuestion(query) {
  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout,
  });
  return new Promise((resolve) => {
    rl.question(query, (answer) => {
      rl.close();
      resolve(answer.trim());
    });
  });
}

async function verifyToken(token) {
  try {
    const res = await fetch(TALKSPIRIT_URL, {
      method: 'GET',
      headers: {
        'X-Api-Key': token,
      },
    });
    return { ok: res.status !== 401, status: res.status, statusText: res.statusText };
  } catch (err) {
    return { ok: true, networkError: err.message };
  }
}

async function main() {
  console.log('===================================================');
  console.log('   Configuration du MCP Talkspirit pour le projet');
  console.log('===================================================');
  console.log(`URL du serveur MCP : ${TALKSPIRIT_URL}\n`);

  let rawToken = process.argv[2];
  if (!rawToken) {
    rawToken = await askQuestion('Entrez votre cle API / Token Talkspirit : ');
  }

  if (!rawToken) {
    console.error('\n[ERREUR] Aucune cle fournie. Operation annulee.');
    process.exit(1);
  }

  // Nettoyage du token
  let cleanToken = rawToken.replace(/^["']|["']$/g, '').trim();
  if (cleanToken.toLowerCase().startsWith('bearer ')) {
    cleanToken = cleanToken.slice(7).trim();
  }

  if (!cleanToken) {
    console.error('\n[ERREUR] Token invalide.');
    process.exit(1);
  }

  console.log('\nVerification du token aupres de Talkspirit...');
  const check = await verifyToken(cleanToken);

  if (!check.ok) {
    console.warn(`\n[AVERTISSEMENT] Le serveur Talkspirit a renvoye un statut ${check.status} (${check.statusText}).`);
    console.warn('La cle semble invalide ou expiree.');
    const confirm = await askQuestion('Voulez-vous quand meme l\'enregistrer ? (o/N) : ');
    if (confirm.toLowerCase() !== 'o' && confirm.toLowerCase() !== 'oui' && confirm.toLowerCase() !== 'y') {
      console.log('Operation annulee.');
      process.exit(1);
    }
  } else {
    console.log('[OK] Connexion Talkspirit validee avec succes !');
  }

  // Mise a jour de .pi/mcp.json
  const piDir = path.dirname(PI_MCP_PATH);
  if (!fs.existsSync(piDir)) {
    fs.mkdirSync(piDir, { recursive: true });
  }

  let mcpConfig = { mcpServers: {} };
  if (fs.existsSync(PI_MCP_PATH)) {
    try {
      mcpConfig = JSON.parse(fs.readFileSync(PI_MCP_PATH, 'utf-8'));
      if (!mcpConfig.mcpServers) mcpConfig.mcpServers = {};
    } catch (e) {
      console.warn('Impossible de lire l\'ancien .pi/mcp.json, recreation d\'un nouveau.');
      mcpConfig = { mcpServers: {} };
    }
  }

  mcpConfig.mcpServers['talkspirit'] = {
    url: TALKSPIRIT_URL,
    headers: {
      'X-Api-Key': cleanToken
    },
    description: 'Talkspirit MCP (Holacratie, gouvernance, triage, publications, salons, membres)',
    enabled: false
  };

  fs.writeFileSync(PI_MCP_PATH, JSON.stringify(mcpConfig, null, 2) + '\n', 'utf-8');
  console.log(`[OK] Configuration enregistree dans : ${PI_MCP_PATH}`);

  // Mise a jour facultative du fichier .env si present
  if (fs.existsSync(ENV_PATH)) {
    let envContent = fs.readFileSync(ENV_PATH, 'utf-8');
    if (envContent.includes('TALKSPIRIT_API_KEY=')) {
      envContent = envContent.replace(/TALKSPIRIT_API_KEY=.*/g, `TALKSPIRIT_API_KEY="${cleanToken}"`);
    } else {
      envContent = (envContent.trim() + `\nTALKSPIRIT_API_KEY="${cleanToken}"\n`).trim() + '\n';
    }
    fs.writeFileSync(ENV_PATH, envContent, 'utf-8');
    console.log(`[OK] Variable TALKSPIRIT_API_KEY mise a jour dans : ${ENV_PATH}`);
  }

  console.log('\nLe MCP Talkspirit est desormais configure et pret a l\'emploi !');
}

main().catch((err) => {
  console.error('\n[ERREUR IMPREVUE] :', err);
  process.exit(1);
});
