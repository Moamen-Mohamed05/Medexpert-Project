export default function PatientContextForm() {
  return (
    <section className="panel patient-context">
      <div className="section-title"><div><h3>Patient context</h3><p>Optional context for your record</p></div><span className="optional">Optional</span></div>
      <div className="context-fields">
        <label>Age range<select defaultValue=""><option value="">Not provided</option><option>Under 18</option><option>18–39</option><option>40–59</option><option>60+</option></select></label>
        <label>Sample date<input type="date" /></label>
      </div>
    </section>
  );
}
