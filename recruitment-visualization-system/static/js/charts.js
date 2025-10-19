// This file contains JavaScript code for rendering charts in the recruitment visualization system.

document.addEventListener('DOMContentLoaded', function () {
    // Function to render job analysis chart
    function renderJobAnalysisChart(data) {
        const ctx = document.getElementById('jobAnalysisChart').getContext('2d');
        const jobAnalysisChart = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: data.labels,
                datasets: [{
                    label: 'Job Openings',
                    data: data.values,
                    backgroundColor: 'rgba(75, 192, 192, 0.2)',
                    borderColor: 'rgba(75, 192, 192, 1)',
                    borderWidth: 1
                }]
            },
            options: {
                scales: {
                    y: {
                        beginAtZero: true
                    }
                }
            }
        });
    }

    // Function to render skill analysis chart
    function renderSkillAnalysisChart(data) {
        const ctx = document.getElementById('skillAnalysisChart').getContext('2d');
        const skillAnalysisChart = new Chart(ctx, {
            type: 'pie',
            data: {
                labels: data.labels,
                datasets: [{
                    label: 'Skill Demand',
                    data: data.values,
                    backgroundColor: [
                        'rgba(255, 99, 132, 0.2)',
                        'rgba(54, 162, 235, 0.2)',
                        'rgba(255, 206, 86, 0.2)',
                        'rgba(75, 192, 192, 0.2)',
                        'rgba(153, 102, 255, 0.2)'
                    ],
                    borderColor: [
                        'rgba(255, 99, 132, 1)',
                        'rgba(54, 162, 235, 1)',
                        'rgba(255, 206, 86, 1)',
                        'rgba(75, 192, 192, 1)',
                        'rgba(153, 102, 255, 1)'
                    ],
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        position: 'top',
                    },
                    title: {
                        display: true,
                        text: 'Skill Demand Analysis'
                    }
                }
            }
        });
    }

    // Fetch data and render charts
    async function fetchDataAndRenderCharts() {
        try {
            const response = await fetch('/api/job-analysis-data');
            const jobData = await response.json();
            renderJobAnalysisChart(jobData);

            const skillResponse = await fetch('/api/skill-analysis-data');
            const skillData = await skillResponse.json();
            renderSkillAnalysisChart(skillData);
        } catch (error) {
            console.error('Error fetching data:', error);
        }
    }

    fetchDataAndRenderCharts();
});