import React from "react";

export default function Report() {
  return (
    <div className="p-6">
      <h1 className="text-3xl font-bold mb-4">Report Generation</h1>

      <div className="bg-white p-5 rounded-xl shadow">
        <h2 className="text-xl font-semibold mb-2">Included Reports:</h2>
        <ul className="list-disc ml-6 mb-4">
          <li>Performance Analysis</li>
          <li>Stress Analysis</li>
        </ul>

        <button className="bg-indigo-600 text-white px-4 py-2 rounded-lg hover:bg-indigo-700">
          Generate Report
        </button>
      </div>
    </div>
  );
}