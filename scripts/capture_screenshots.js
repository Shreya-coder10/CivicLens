const puppeteer = require('puppeteer-core');
const fs = require('fs');
const path = require('path');

const CHROME_PATH = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const OUT_DIR = path.join(__dirname, '..', 'public', 'screenshots');

if (!fs.existsSync(OUT_DIR)) {
  fs.mkdirSync(OUT_DIR, { recursive: true });
}

async function capture() {
  console.log('Launching Chrome from:', CHROME_PATH);
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox', '--disable-gpu'],
    defaultViewport: { width: 1280, height: 800, deviceScaleFactor: 1.5 }
  });

  const page = await browser.newPage();

  // 1. Landing Page
  console.log('Capturing Landing Page...');
  await page.goto('http://localhost:3000/', { waitUntil: 'networkidle2', timeout: 30000 });
  await page.screenshot({ path: path.join(OUT_DIR, 'landing_page.png'), fullPage: false });

  // 2. Public Issues Page
  console.log('Capturing Public Issues Page...');
  await page.goto('http://localhost:3000/issues', { waitUntil: 'networkidle2', timeout: 30000 });
  await page.screenshot({ path: path.join(OUT_DIR, 'issues_page.png'), fullPage: false });

  // 3. Community Map Page
  console.log('Capturing Community Map Page...');
  await page.goto('http://localhost:3000/map', { waitUntil: 'networkidle2', timeout: 30000 });
  await new Promise(r => setTimeout(r, 2000)); // wait for Leaflet tiles
  await page.screenshot({ path: path.join(OUT_DIR, 'map_page.png'), fullPage: false });

  // 4. Login Page
  console.log('Capturing Login Page...');
  await page.goto('http://localhost:3000/login', { waitUntil: 'networkidle2', timeout: 30000 });
  await page.screenshot({ path: path.join(OUT_DIR, 'login_page.png'), fullPage: false });

  // 5. Sign in as Citizen and capture Report Issue Page & Dashboard
  console.log('Logging in as Citizen...');
  await page.type('#email', 'aarav.sharma@example.com');
  await page.type('#password', 'Citizen@123!');
  await page.click('button[type="submit"]');
  await page.waitForNavigation({ waitUntil: 'networkidle2', timeout: 15000 }).catch(() => {});
  await new Promise(r => setTimeout(r, 1500));

  console.log('Capturing Citizen Dashboard...');
  await page.screenshot({ path: path.join(OUT_DIR, 'citizen_dashboard.png'), fullPage: false });

  console.log('Capturing Report Issue Page...');
  await page.goto('http://localhost:3000/dashboard/report', { waitUntil: 'networkidle2', timeout: 30000 });
  await new Promise(r => setTimeout(r, 2000)); // wait for map in form
  await page.screenshot({ path: path.join(OUT_DIR, 'report_issue_page.png'), fullPage: false });

  // 6. Sign in as Admin and capture Admin Triage & Analytics
  console.log('Logging in as Admin...');
  await page.goto('http://localhost:3000/login', { waitUntil: 'networkidle2', timeout: 30000 });
  await page.evaluate(() => {
    localStorage.clear();
  });
  await page.type('#email', 'admin@civiclens.gov');
  await page.type('#password', 'Admin@CivicLens2026!');
  await page.click('button[type="submit"]');
  await page.waitForNavigation({ waitUntil: 'networkidle2', timeout: 15000 }).catch(() => {});
  await new Promise(r => setTimeout(r, 1500));

  console.log('Capturing Admin Triage Portal...');
  await page.goto('http://localhost:3000/admin', { waitUntil: 'networkidle2', timeout: 30000 });
  await page.screenshot({ path: path.join(OUT_DIR, 'admin_triage_page.png'), fullPage: false });

  console.log('Capturing Admin Analytics...');
  await page.goto('http://localhost:3000/admin/analytics', { waitUntil: 'networkidle2', timeout: 30000 });
  await new Promise(r => setTimeout(r, 1500));
  await page.screenshot({ path: path.join(OUT_DIR, 'admin_analytics_page.png'), fullPage: false });

  await browser.close();
  console.log('All fresh screenshots captured successfully into:', OUT_DIR);
}

capture().catch(err => {
  console.error('Screenshot capture failed:', err);
  process.exit(1);
});
