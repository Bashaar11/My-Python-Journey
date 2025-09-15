document.getElementById('toggleMode').addEventListener('click', () => {
    document.body.classList.toggle('dark');
    let modeButton = document.getElementById('toggleMode');
    modeButton.textContent = document.body.classList.contains('dark') ? 'Light Mode' : 'Dark Mode';
});

// Event listener for Ratio/Proportion type selection
document.getElementById('ratioTypeWrapper').addEventListener('change', () => {
    const type = document.querySelector('input[name="ratio"]:checked').value;
    const ratioInputs = document.getElementById('ratioInputs');
    const proportionInputs = document.getElementById('proportionInputs');
    const selectedRatioTypeSpan = document.getElementById('selectedRatioType');

    selectedRatioTypeSpan.textContent = type.charAt(0).toUpperCase() + type.slice(1);

    if (type === 'ratio') {
        proportionInputs.style.opacity = '0';
        proportionInputs.style.maxHeight = '0';
        proportionInputs.style.overflow = 'hidden';
        setTimeout(() => {
            proportionInputs.style.display = 'none';
            ratioInputs.style.display = 'flex';
            setTimeout(() => {
                ratioInputs.style.opacity = '1';
                ratioInputs.style.maxHeight = '100px'; // Adjust as needed for content height
            }, 50);
        }, 300); // Wait for fade out
    } else { // type === 'proportion'
        ratioInputs.style.opacity = '0';
        ratioInputs.style.maxHeight = '0';
        ratioInputs.style.overflow = 'hidden';
        setTimeout(() => {
            ratioInputs.style.display = 'none';
            proportionInputs.style.display = 'flex';
            setTimeout(() => {
                proportionInputs.style.opacity = '1';
                proportionInputs.style.maxHeight = '200px'; // Adjust as needed for content height
            }, 50);
        }, 300); // Wait for fade out
    }
});

document.getElementById('formType').addEventListener('change', () => {
    const type = document.getElementById('formType').value;
    const formSideInput = document.getElementById('formSideInput');

    if (type === 'mixed' || type === 'mixedProper') {
        formSideInput.style.display = 'block';
        setTimeout(() => {
            formSideInput.style.opacity = '1';
            formSideInput.style.maxHeight = '100px'; // Adjust as needed
        }, 50);
    } else {
        formSideInput.style.opacity = '0';
        formSideInput.style.maxHeight = '0';
        setTimeout(() => {
            formSideInput.style.display = 'none';
        }, 300);
    }
});

function addInput(containerId) {
    let mainContainer = document.getElementById("lcmInputs")
    let container = document.getElementById(containerId);

    mainContainer.innerHTML += `<div class="number-input">
                            <input type="number" class="form-control calc-input mb-2" placeholder="Enter Number">
                        </div>`
    // let wrapper = document.createElement('div');
    // wrapper.className = 'number-input';
    // let input = document.createElement('input');
    // input.type = 'number';
    // input.className = 'form-control calc-input mb-2';
    // input.placeholder = 'Enter Number';
    // wrapper.appendChild(input);
    // container.appendChild(wrapper);

    // Animate in
    wrapper.style.opacity = '0';
    wrapper.style.maxHeight = '0';
    wrapper.style.overflow = 'hidden';
    setTimeout(() => {
        wrapper.style.transition = 'max-height 0.3s ease-out, opacity 0.3s ease-out';
        wrapper.style.maxHeight = '50px'; // Approximate height of input
        wrapper.style.opacity = '1';
    }, 10);
}

function addFractionInput() {
    let container = document.getElementById('fractionInputs');
    let fractionPair = document.createElement('div');
    fractionPair.className = 'fraction-pair mb-3';
    container.innerHTML += `
        <div class="fraction-pair mb-3">
                            <div class=""><input type="number" class="form-control calc-input numerator"
                                    placeholder="Numerator">
                            </div>
                            <div class="mt-2"><input type="number" class="form-control calc-input denominator"
                                    placeholder="Denominator"></div>
                        </div>
                        <div class="fraction-pair mb-3">
                            <div class="mt-4"><input type="number" class="form-control calc-input numerator"
                                    placeholder="Numerator">
                            </div>
                            <div class="mt-2"><input type="number" class="form-control calc-input denominator"
                                    placeholder="Denominator"></div>
                        </div>
    `;

    // Animate in
    fractionPair.style.opacity = '0';
    fractionPair.style.maxHeight = '0';
    fractionPair.style.overflow = 'hidden';
    setTimeout(() => {
        fractionPair.style.transition = 'max-height 0.3s ease-out, opacity 0.3s ease-out';
        fractionPair.style.maxHeight = '120px'; // Approximate height of fraction pair
        fractionPair.style.opacity = '1';
    }, 10);
}

function removeFractionInput() {
    const fractionPairs = document.querySelectorAll('#fractionInputs .fraction-pair');
    if (fractionPairs.length > 2) {
        let lastPair = fractionPairs[fractionPairs.length - 1];
        lastPair.style.transition = 'max-height 0.3s ease-in, opacity 0.3s ease-in';
        lastPair.style.opacity = '0';
        lastPair.style.maxHeight = '0';
        lastPair.style.overflow = 'hidden';
        setTimeout(() => {
            lastPair.remove();
        }, 300); // Match transition duration
    } else {
        alert('At least two fractions are required.');
    }
}

function removeNumberInput() {
    const numberInputs = document.querySelectorAll('#lcmInputs .number-input');
    if (numberInputs.length > 2) {
        let lastInput = numberInputs[numberInputs.length - 1];
        lastInput.style.transition = 'max-height 0.3s ease-in, opacity 0.3s ease-in';
        lastInput.style.opacity = '0';
        lastInput.style.maxHeight = '0';
        lastInput.style.overflow = 'hidden';
        setTimeout(() => {
            lastInput.remove();
        }, 300); // Match transition duration
    } else {
        alert('At least two numbers are required for LCM.');
    }
}

function gcd(a, b) {
    return b === 0 ? a : gcd(b, a % b);
}

function lcm(a, b) {
    if (a === 0 || b === 0) return 0;
    return Math.abs(a * b) / gcd(a, b);
}

function calculateLCM() {
    let inputs = document.querySelectorAll('#lcmInputs input');
    let numbers = Array.from(inputs).map(input => parseInt(input.value)).filter(num => !isNaN(num));

    if (numbers.length < 2) {
        document.getElementById('lcmResult').innerText = "Enter at least two numbers.";
        return;
    }

    let result = numbers.reduce((a, b) => lcm(a, b));
    document.getElementById('lcmResult').innerText = `LCM: ${result}`;
}

let currentSelectedOperation = 'Addition';

function updateSelectedOperation() {
    const selectedRadio = document.querySelector('input[name="flag"]:checked');
    if (selectedRadio) {
        const operationMap = {
            'add': 'Addition',
            'subtract': 'Subtraction',
            'multiply': 'Multiplication',
            'divide': 'Division'
        };
        currentSelectedOperation = operationMap[selectedRadio.value];
        document.getElementById('operationName').textContent = currentSelectedOperation;
    }
}

function updateSelectedRatioType() {
    const selectedRadio = document.querySelector('input[name="ratio"]:checked');
    if (selectedRadio) {
        document.getElementById('selectedRatioType').textContent = selectedRadio.value.charAt(0).toUpperCase() + selectedRadio.value.slice(1);
    }
}


document.addEventListener('DOMContentLoaded', function () {
    const dropdownCheckbox = document.getElementById('dropdown');
    const radioButtons = document.querySelectorAll('input[name="flag"]');
    const dropdownOptions = document.querySelectorAll('.select-wrapper ul li label');
    const ratioRadioButtons = document.querySelectorAll('input[name="ratio"]');
    const dropdownCheckbox2 = document.getElementById('dropdown2');
    const dropdownOptions2 = document.querySelectorAll('.select-wrapper2 ul li label');


    // Set initial selection for fraction operation
    updateSelectedOperation();

    // Listen for radio button changes for fraction operation
    radioButtons.forEach(radio => {
        radio.addEventListener('change', updateSelectedOperation);
    });

    // Listen for dropdown option clicks for fraction operation
    dropdownOptions.forEach(option => {
        option.addEventListener('click', function () {
            updateSelectedOperation();
            setTimeout(() => {
                dropdownCheckbox.checked = false;
            }, 100);
        });
    });

    document.addEventListener('click', function (event) {
        const dropdownContainer = document.querySelector('.ui-wrapper');
        if (dropdownContainer && !dropdownContainer.contains(event.target) && dropdownCheckbox.checked) {
            dropdownCheckbox.checked = false;
            setTimeout(updateSelectedOperation, 50);
        }
    });

    // Ratio/Proportion Dropdown Initialization and Listeners
    updateSelectedRatioType(); // Set initial text

    ratioRadioButtons.forEach(radio => {
        radio.addEventListener('change', function () {
            updateSelectedRatioType();
            // Close the ratio dropdown when an option is selected
            document.getElementById('dropdown2').checked = false;
        });
    });

    dropdownOptions2.forEach(option => {
        option.addEventListener('click', function () {
            updateSelectedRatioType();
            setTimeout(() => {
                dropdownCheckbox2.checked = false;
            }, 100);
        });
    });

    document.addEventListener('click', function (event) {
        const dropdownContainer2 = document.querySelector('.ui-wrapper2');
        if (dropdownContainer2 && !dropdownContainer2.contains(event.target) && dropdownCheckbox2.checked) {
            dropdownCheckbox2.checked = false;
            setTimeout(updateSelectedRatioType, 50);
        }
    });


    // Initial display for ratio/proportion inputs
    const initialRatioSelection = document.querySelector('input[name="ratio"]:checked').value;
    document.getElementById('ratioInputs').style.display = initialRatioSelection === 'ratio' ? 'flex' : 'none';
    document.getElementById('proportionInputs').style.display = initialRatioSelection === 'proportion' ? 'flex' : 'none';

    // Set initial state for form converter with animation properties
    const initialFormType = document.getElementById('formType').value;
    const formSideInput = document.getElementById('formSideInput');
    if (initialFormType === 'mixed' || initialFormType === 'mixedProper') {
        formSideInput.style.display = 'block';
        formSideInput.style.maxHeight = '100px'; // Set initial max-height
        formSideInput.style.opacity = '1'; // Set initial opacity
    } else {
        formSideInput.style.display = 'none';
        formSideInput.style.maxHeight = '0';
        formSideInput.style.opacity = '0';
    }
    // Add transition to formSideInput for future changes
    formSideInput.style.transition = 'max-height 0.3s ease-out, opacity 0.3s ease-out';


    // Initialize the max-height and opacity for lcmInputs and fractionInputs for smooth transitions
    const lcmInputsDiv = document.getElementById('lcmInputs');
    lcmInputsDiv.querySelectorAll('.number-input').forEach(inputDiv => {
        inputDiv.style.maxHeight = '50px';
        inputDiv.style.opacity = '1';
        inputDiv.style.transition = 'max-height 0.3s ease-out, opacity 0.3s ease-out';
    });

    const fractionInputsDiv = document.getElementById('fractionInputs');
    fractionInputsDiv.querySelectorAll('.fraction-pair').forEach(pairDiv => {
        pairDiv.style.maxHeight = '120px';
        pairDiv.style.opacity = '1';
        pairDiv.style.transition = 'max-height 0.3s ease-out, opacity 0.3s ease-out';
    });
});


function simplifyFractions() {
    let selectedOperation = document.querySelector('input[name="flag"]:checked').value;
    let numerators = document.querySelectorAll('#fractionInputs .numerator');
    let denominators = document.querySelectorAll('#fractionInputs .denominator');

    let nums = [], dens = [];
    numerators.forEach(n => nums.push(parseInt(n.value)));
    denominators.forEach(d => dens.push(parseInt(d.value)));

    if (nums.some(isNaN) || dens.some(isNaN) || nums.length === 0 || dens.length === 0) {
        document.getElementById('fractionResult').innerText = 'Please fill all fraction fields correctly.';
        return;
    }

    let commonDenominator;
    let resultNumerator;

    if (selectedOperation === 'add' || selectedOperation === 'subtract') {
        if (dens.length === 1) { // Handle single fraction
            commonDenominator = dens[0];
            resultNumerator = nums[0];
        } else {
            commonDenominator = dens.reduce((a, b) => lcm(a, b));
            let newNums = nums.map((n, i) => n * (commonDenominator / dens[i]));
            resultNumerator = newNums.reduce((a, b) => selectedOperation === 'add' ? a + b : a - b);
        }
    } else if (selectedOperation === 'multiply') {
        resultNumerator = nums.reduce((a, b) => a * b);
        commonDenominator = dens.reduce((a, b) => a * b);
    } else if (selectedOperation === 'divide') {
        if (nums.length !== 2 || dens.length !== 2) {
            document.getElementById('fractionResult').innerText = 'Division currently supports only two fractions.';
            return;
        }
        resultNumerator = nums[0] * dens[1];
        commonDenominator = dens[0] * nums[1];
    }

    let commonDivisor = gcd(Math.abs(resultNumerator), Math.abs(commonDenominator));
    let simplifiedNumerator = resultNumerator / commonDivisor;
    let simplifiedDenominator = commonDenominator / commonDivisor;

    document.getElementById('fractionResult').innerText = `Result: ${simplifiedNumerator}/${simplifiedDenominator}`;
}

function calculateRatioOrProportion() {
    let type = document.querySelector('input[name="ratio"]:checked').value;

    if (type === 'ratio') {
        let a = parseInt(document.getElementById('ratio1').value);
        let b = parseInt(document.getElementById('ratio2').value);

        if (isNaN(a) || isNaN(b)) {
            document.getElementById('ratioResult').innerText = 'Please fill both numbers.';
            return;
        }

        let divisor = gcd(a, b);
        document.getElementById('ratioResult').innerText = `Ratio: ${a / divisor} : ${b / divisor}`;
    } else { // type === 'proportion'
        let prop1 = parseInt(document.getElementById('prop1').value);
        let prop2 = document.getElementById('prop2').value; // This is the unknown, so keep it as string for initial check
        let prop3 = parseInt(document.getElementById('prop3').value);
        let prop4 = parseInt(document.getElementById('prop4').value);

        let missingCount = [prop1, prop2, prop3, prop4].filter(val => val === '' || isNaN(parseInt(val))).length;

        if (missingCount > 1) {
            document.getElementById('ratioResult').innerText = 'Only one value can be unknown in a proportion.';
            return;
        }
        if (missingCount === 0) {
            // All values are filled, check if it's a valid proportion
            if ((prop1 * prop4) === (prop2 * prop3)) {
                document.getElementById('ratioResult').innerText = `${prop1} : ${prop2} = ${prop3} : ${prop4} is a valid proportion.`;
            } else {
                document.getElementById('ratioResult').innerText = `${prop1} : ${prop2} = ${prop3} : ${prop4} is NOT a valid proportion.`;
            }
            return;
        }

        let unknownValue;
        if (prop2 === '') { // prop2 is the unknown
            if (isNaN(prop1) || isNaN(prop3) || isNaN(prop4) || prop1 === 0) {
                document.getElementById('ratioResult').innerText = 'Please fill all known proportion fields, and ensure the first value is not zero for calculation.';
                return;
            }
            unknownValue = (prop3 * prop4) / prop1;
            document.getElementById('ratioResult').innerText = `${prop1} : ${unknownValue} = ${prop3} : ${prop4}\nValue of unknown: ${unknownValue}`;
        } else if (isNaN(prop1)) {
            if (isNaN(prop2) || isNaN(prop3) || isNaN(prop4) || prop4 === 0) {
                document.getElementById('ratioResult').innerText = 'Please fill all known proportion fields, and ensure the fourth value is not zero for calculation.';
                return;
            }
            unknownValue = (prop2 * prop3) / prop4;
            document.getElementById('ratioResult').innerText = `${unknownValue} : ${prop2} = ${prop3} : ${prop4}\nValue of unknown: ${unknownValue}`;
        } else if (isNaN(prop3)) {
            if (isNaN(prop1) || isNaN(prop2) || isNaN(prop4) || prop2 === 0) {
                document.getElementById('ratioResult').innerText = 'Please fill all known proportion fields, and ensure the second value is not zero for calculation.';
                return;
            }
            unknownValue = (prop1 * prop4) / prop2;
            document.getElementById('ratioResult').innerText = `${prop1} : ${prop2} = ${unknownValue} : ${prop4}\nValue of unknown: ${unknownValue}`;
        } else if (isNaN(prop4)) {
            if (isNaN(prop1) || isNaN(prop2) || isNaN(prop3) || prop3 === 0) {
                document.getElementById('ratioResult').innerText = 'Please fill all known proportion fields, and ensure the third value is not zero for calculation.';
                return;
            }
            unknownValue = (prop2 * prop3) / prop1;
            document.getElementById('ratioResult').innerText = `${prop1} : ${prop2} = ${prop3} : ${unknownValue}\nValue of unknown: ${unknownValue}`;
        }
    }
}


function convertForm() {
    let type = document.querySelector('input[name="formtype"]:checked').value;
    let numeratorInput = document.getElementById('formNumerator');
    let denominatorInput = document.getElementById('formDenominator');
    let sideNumberInput = document.getElementById('formSideNumber');

    let numerator = parseInt(numeratorInput.value);
    let denominator = parseInt(denominatorInput.value);
    let sideNumber = parseInt(sideNumberInput.value);

    // Common validation for numerator and denominator
    if (isNaN(numerator) || isNaN(denominator) || denominator === 0) {
        document.getElementById('formResult').innerText = 'Please enter valid numerator and non-zero denominator.';
        return;
    }

    if (type === 'improper') {
        if (numerator < denominator) {
            document.getElementById('formResult').innerText = `This is already a proper fraction: ${numerator}/${denominator}`;
            return;
        }
        let whole = Math.floor(numerator / denominator);
        let remainder = numerator % denominator;
        if (remainder === 0) {
            document.getElementById('formResult').innerText = `Whole Number: ${whole}`;
        } else {
            document.getElementById('formResult').innerText = `Mixed Fraction: ${whole} ${remainder}/${denominator}`;
        }
    } else if (type === 'mixed') {
        if (isNaN(sideNumber)) {
            document.getElementById('formResult').innerText = 'Please enter a side number for mixed fraction conversion.';
            return;
        }
        let resultNumerator = (denominator * sideNumber) + numerator;
        document.getElementById('formResult').innerText = `Improper Fraction: ${resultNumerator}/${denominator}`;
    } else if (type === 'mixedProper') {
        if (isNaN(sideNumber)) {
            document.getElementById('formResult').innerText = 'Please enter a side number for mixed to proper fraction conversion.';
            return;
        }
        // First convert mixed to improper
        let improperNumerator = (denominator * sideNumber) + numerator;
        // Then convert improper to proper (which is actually mixed form or whole number)
        let whole = Math.floor(improperNumerator / denominator);
        let remainder = improperNumerator % denominator;
        if (remainder === 0) {
            document.getElementById('formResult').innerText = `Whole Number: ${whole}`;
        } else {
            document.getElementById('formResult').innerText = `Proper Fraction (Mixed Form): ${whole} ${remainder}/${denominator}`;
        }
    }
}



// ========== Ratio/Proportion Selection ========== //
function updateRatioSelection() {
    const selected = document.querySelector('input[name="ratio"]:checked').value;
    const dropdown = document.getElementById('dropdown2');

    // Show/hide input sections
    document.getElementById('ratioInputs').style.display = selected === 'ratio' ? 'block' : 'none';
    document.getElementById('proportionInputs').style.display = selected === 'proportion' ? 'block' : 'none';

    // Close dropdown
    dropdown.checked = false;
}

document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('input[name="ratio"]').forEach(radio => {
        radio.addEventListener('change', updateRatioSelection);
    });

    updateRatioSelection(); // Call on load to set initial view
});



// FORM TYPE DROPDOWN
function updateFormTypeSelection() {
    const selected = document.querySelector('input[name="formtype"]:checked');
    const dropdown = document.getElementById('dropdown3');

    if (selected) {
        const labelMap = {
            improper: "Improper to Proper",
            mixed: "Mixed to Improper",
            mixedProper: "Mixed to Proper"
        };
        document.getElementById('formTypeSelectedLabel').textContent = labelMap[selected.value];

        // show/hide extra input
        const formSideInput = document.getElementById('formSideInput');
        if (selected.value === "mixed" || selected.value === "mixedProper") {
            formSideInput.style.display = "block";
        } else {
            formSideInput.style.display = "none";
        }

        // close dropdown
        dropdown.checked = false;
    }
}

document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('input[name="formtype"]').forEach(radio => {
        radio.addEventListener('change', updateFormTypeSelection);
    });

    updateFormTypeSelection(); // initial load
});
