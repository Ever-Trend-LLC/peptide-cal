"use strict";

(function () {
  var number = new Intl.NumberFormat("en-US", { maximumSignificantDigits: 8 });
  var modes = {
    iu: { top: "amount", bottom: "factor", unit: "mcg" },
    dose: { top: "mass", bottom: "concentration", unit: "mL" },
    concentration: { top: "mass", bottom: "volume", unit: "mg/mL" }
  };

  function render(form) {
    var mode = modes[form.dataset.referenceConversion];
    var top = form.elements[mode.top];
    var bottom = form.elements[mode.bottom];
    var output = form.querySelector("output");
    if (top.validity.badInput || bottom.validity.badInput) {
      output.textContent = "Enter valid numbers.";
      return;
    }
    if (top.value === "" || bottom.value === "") {
      output.textContent = "Enter the values above.";
      return;
    }
    var result = top.valueAsNumber / bottom.valueAsNumber;
    if (!(top.valueAsNumber > 0) || !(bottom.valueAsNumber > 0)) {
      output.textContent = "Enter numbers greater than zero.";
    } else if (!Number.isFinite(result) || result === 0) {
      output.textContent = "The result is out of range.";
    } else {
      output.textContent = number.format(result) + " " + mode.unit;
    }
  }

  document.querySelectorAll("[data-reference-conversion]").forEach(function (form) {
    form.addEventListener("input", function () { render(form); });
    form.addEventListener("submit", function (event) { event.preventDefault(); });
    render(form);
  });
})();
