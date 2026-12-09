import { Check } from "lucide-react";

const steps = [
  "Select Condition",
  "Upload Report",
  "Verify Markers",
  "Prolog Screening",
];

export default function WorkflowSteps({ currentStep }) {
  return (
    <ol className="workflow-steps" aria-label="Screening workflow progress">
      {steps.map((label, index) => {
        const step = index + 1;
        const state = step < currentStep ? "complete" : step === currentStep ? "active" : "upcoming";
        return (
          <li className={`workflow-step ${state}`} key={label} aria-current={state === "active" ? "step" : undefined}>
            <span className="workflow-step-number">
              {state === "complete" ? <Check size={14} aria-hidden="true" /> : step}
            </span>
            <span className="workflow-step-label">{label}</span>
          </li>
        );
      })}
    </ol>
  );
}
