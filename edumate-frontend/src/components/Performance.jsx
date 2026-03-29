import React from "react";

export default function Performance() {

  const handleGenerateReport = async () => {
    try {
      const user = JSON.parse(localStorage.getItem("user"));

      if (!user || !user._id) {
        alert("User not found. Please login again.");
        return;
      }

      const response = await fetch(
        `http://localhost:5000/api/report/generate-report?student_id=${user._id}`
      );

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const blob = await response.blob();

      const url = window.URL.createObjectURL(blob);
      const link = document.createElement("a");
      link.href = url;
      link.download = "Student_Report.pdf";

      document.body.appendChild(link);
      link.click();
      link.remove();

    } catch (error) {
      console.error("FULL ERROR:", error);
      alert("Report generation failed");
    }
  };

  return (
    <div>
      <h1 className="text-3xl font-bold mb-4">Performance Analysis</h1>

      <div className="mt-6 flex justify-center">
        <button
          onClick={handleGenerateReport}
          className="bg-green-600 text-white px-6 py-2 rounded-lg hover:bg-green-700"
        >
          Generate Full Report
        </button>
      </div>
    </div>
  );
}