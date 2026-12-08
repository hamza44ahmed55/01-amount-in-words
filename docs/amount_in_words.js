// Arabic amount in words, for cheques.
// Same rules as the Python version in this repository, ported to the browser
// so it runs with no install.

const ONES = ['صفر', 'واحد', 'اثنان', 'ثلاثة', 'أربعة', 'خمسة', 'ستة', 'سبعة', 'ثمانية', 'تسعة'];
const TEENS = ['عشرة', 'أحد عشر', 'اثنا عشر', 'ثلاثة عشر', 'أربعة عشر', 'خمسة عشر',
  'ستة عشر', 'سبعة عشر', 'ثمانية عشر', 'تسعة عشر'];
const TENS = { 2: 'عشرون', 3: 'ثلاثون', 4: 'أربعون', 5: 'خمسون', 6: 'ستون', 7: 'سبعون', 8: 'ثمانون', 9: 'تسعون' };
const HUNDREDS = ['', 'مئة', 'مئتان', 'ثلاثمئة', 'أربعمئة', 'خمسمئة', 'ستمئة', 'سبعمئة', 'ثمانمئة', 'تسعمئة'];

function below100(number) {
  if (number < 10) return ONES[number];
  if (number < 20) return TEENS[number - 10];
  const tens = Math.floor(number / 10);
  const ones = number % 10;
  if (ones === 0) return TENS[tens];
  return `${ONES[ones]} و${TENS[tens]}`;
}

function below1000(number) {
  const parts = [];
  const hundreds = Math.floor(number / 100);
  const rest = number % 100;
  if (hundreds) parts.push(HUNDREDS[hundreds]);
  if (rest) parts.push(below100(rest));
  return parts.join(' و');
}

function thousands(number) {
  if (number === 1) return 'ألف';
  if (number === 2) return 'ألفان';
  if (number <= 10) return `${below1000(number)} آلاف`;
  if (number <= 99) return `${below1000(number)} ألفاً`;
  return `${below1000(number)} ألف`;
}

function millions(number) {
  if (number === 1) return 'مليون';
  if (number === 2) return 'مليونان';
  if (number <= 10) return `${below1000(number)} ملايين`;
  if (number <= 99) return `${below1000(number)} مليوناً`;
  return `${below1000(number)} مليون`;
}

function numberToWords(number) {
  if (!Number.isInteger(number) || number < 0 || number > 999999999) {
    throw new Error('the amount must be between 0 and 999,999,999');
  }
  if (number === 0) return ONES[0];

  const millionCount = Math.floor(number / 1000000);
  const rest = number % 1000000;
  const thousandCount = Math.floor(rest / 1000);
  const units = rest % 1000;

  const parts = [];
  if (millionCount) parts.push(millions(millionCount));
  if (thousandCount) parts.push(thousands(thousandCount));
  if (units) parts.push(below1000(units));
  return parts.join(' و');
}

function currencyWords(amount, singular, dual, few, many) {
  if (amount === 1) return `${singular} واحد`;
  if (amount === 2) return dual;
  if (amount >= 3 && amount <= 10) return `${numberToWords(amount)} ${few}`;
  return `${numberToWords(amount)} ${many}`;
}

// Reads the text a person typed and returns the amount in piastres, so no
// decimal ever touches a float. Accepts 1250.50, 1,250.50 and 1250,50.
function parseAmount(text) {
  const cleaned = String(text).trim().replace(/\s/g, '').replace(/٬/g, '').replace(/٫/g, '.');
  if (!cleaned) throw new Error('Type an amount first');
  let normalised = cleaned;
  if (normalised.includes('.') && normalised.includes(',')) {
    normalised = normalised.replace(/,/g, '');
  } else if (normalised.includes(',')) {
    normalised = normalised.replace(',', '.');
  }
  if (!/^\d*(\.\d{0,2})?$/.test(normalised)) {
    throw new Error(`"${text}" is not an amount. Try 1250.50`);
  }
  const value = Number(normalised);
  if (!Number.isFinite(value)) throw new Error(`"${text}" is not an amount. Try 1250.50`);
  return Math.round(value * 100);
}

function piastresToWords(totalPiastres) {
  if (totalPiastres < 0) throw new Error('a cheque amount cannot be negative');
  if (totalPiastres > 99999999999) throw new Error('the amount must be under 1,000,000,000');

  const pounds = Math.floor(totalPiastres / 100);
  const piastres = totalPiastres % 100;

  const piastrePart = currencyWords(piastres, 'قرش', 'قرشان', 'قروش', 'قرشاً');
  if (pounds === 0 && piastres) return `فقط ${piastrePart} لا غير`;

  const words = [currencyWords(pounds, 'جنيه', 'جنيهان', 'جنيهات', 'جنيهاً')];
  if (piastres) words.push(piastrePart);
  return `فقط ${words.join(' و')} مصرياً لا غير`;
}

function amountToWords(text) {
  return piastresToWords(parseAmount(text));
}

if (typeof module !== 'undefined' && module.exports) {
  module.exports = { amountToWords, piastresToWords, parseAmount, numberToWords };
}
