// Mode Toggle
document.getElementById('toggleMode').addEventListener('click', () => {
    document.body.classList.toggle('dark');
    let modeButton = document.getElementById('toggleMode');
    if (document.body.classList.contains('dark')) {
        modeButton.textContent = 'Light Mode';
    } else {
        modeButton.textContent = 'Dark Mode';
    }
});

// Add More Inputs
function addInput() {
    let input = document.createElement('input');
    input.type = 'number';
    input.className = 'form-control mb-2';
    input.placeholder = 'Enter a number';
    document.getElementById('lcmInputs').appendChild(input);
}

// Calculate GCD
function gcd(a, b) {
    return b == 0 ? a : gcd(b, a % b);
}

// Calculate LCM
function lcm(a, b) {
    return Math.abs(a * b) / gcd(a, b);
}

// Calculate LCM of multiple numbers
function calculateLCM() {
    let inputs = document.querySelectorAll('#lcmInputs input');
    let numbers = [];

    inputs.forEach(input => {
        if (input.value) numbers.push(parseInt(input.value));
    });

    if (numbers.length < 2) {
        document.getElementById('lcmResult').innerText = "Enter at least two numbers.";
        return;
    }

    let result = numbers.reduce((a, b) => lcm(a, b));
    document.getElementById('lcmResult').innerText = `LCM: ${result}`;
}

// Fraction Addition
function addFractions() {
    let num1 = parseInt(document.getElementById('num1').value);
    let den1 = parseInt(document.getElementById('den1').value);
    let num2 = parseInt(document.getElementById('num2').value);
    let den2 = parseInt(document.getElementById('den2').value);

    if (!num1 || !den1 || !num2 || !den2) {
        document.getElementById('fractionResult').innerText = "Please fill all fields.";
        return;
    }

    let commonDenominator = lcm(den1, den2);
    let newNum1 = num1 * (commonDenominator / den1);
    let newNum2 = num2 * (commonDenominator / den2);
    let finalNumerator = newNum1 + newNum2;

    document.getElementById('fractionResult').innerText = `Result: ${finalNumerator}/${commonDenominator}`;
}
