
let forecastChart = null;
let storeChart = null;
let productChart = null;


// =====================================
// COMMON HELPER FUNCTIONS
// =====================================

function getFilterValues() {

    return {
        store: document.getElementById("storeFilter").value,
        item: document.getElementById("itemFilter").value,
        days: document.getElementById("forecastDays").value
    };

}

function formatSales(value) {

    return Number(value).toLocaleString("en-IN", {
        maximumFractionDigits: 2
    });

}

function getBreakdownURL() {

    const filters = getFilterValues();

    const params = new URLSearchParams({
        store: filters.store,
        item: filters.item,
        days: filters.days
    });

    return `/api/breakdown?${params.toString()}`;

}


// =====================================
// 1. DAILY FORECAST CHART
// =====================================

function updateForecastChart() {

    const filters = getFilterValues();

    const params = new URLSearchParams({
        store: filters.store,
        item: filters.item,
        days: filters.days
    });

    fetch(`/api/daily-forecast?${params.toString()}`)

        .then(response => {

            if (!response.ok) {
                throw new Error("Unable to load forecast data");
            }

            return response.json();

        })

        .then(data => {

            if (forecastChart) {
                forecastChart.destroy();
            }

            const ctx = document
                .getElementById("forecastChart")
                .getContext("2d");

            forecastChart = new Chart(ctx, {

                type: "line",

                data: {

                    labels: data.dates,

                    datasets: [{

                        label: "Predicted Sales",

                        data: data.sales,

                        borderColor: "#2563eb",

                        backgroundColor: "rgba(37, 99, 235, 0.12)",

                        borderWidth: 2.5,

                        fill: true,

                        tension: 0.35,

                        pointRadius: data.dates.length > 30 ? 2 : 4,

                        pointHoverRadius: 7,

                        pointBackgroundColor: "#2563eb",

                        pointBorderColor: "#ffffff",

                        pointBorderWidth: 1.5

                    }]

                },

                options: {

                    responsive: true,

                    maintainAspectRatio: false,

                    interaction: {
                        intersect: false,
                        mode: "index"
                    },

                    animation: {
                        duration: 700
                    },

                    plugins: {

                        legend: {
                            display: true,
                            position: "top"
                        },

                        tooltip: {

                            enabled: true,

                            callbacks: {

                                label: function(context) {

                                    return " Predicted Sales: " +
                                        formatSales(context.parsed.y) +
                                        " units";

                                }

                            }

                        }

                    },

                    scales: {

                        x: {

                            title: {
                                display: true,
                                text: "Forecast Date"
                            },

                            ticks: {

                                autoSkip: true,

                                maxTicksLimit: 12,

                                maxRotation: 0,

                                minRotation: 0

                            }

                        },

                        y: {

                            beginAtZero: true,

                            title: {
                                display: true,
                                text: "Predicted Sales (Units)"
                            },

                            ticks: {

                                callback: function(value) {
                                    return formatSales(value);
                                }

                            }

                        }

                    }

                }

            });

        })

        .catch(error => {

            console.error("Forecast Chart Error:", error);

        });

}


// =====================================
// 2. STORE-WISE SALES CHART
// =====================================

function loadStoreChart() {

    fetch(getBreakdownURL())

        .then(response => {

            if (!response.ok) {
                throw new Error("Unable to load store data");
            }

            return response.json();

        })

        .then(data => {

            if (storeChart) {
                storeChart.destroy();
            }

            const ctx = document
                .getElementById("storeChart")
                .getContext("2d");

            storeChart = new Chart(ctx, {

                type: "bar",

                data: {

                    labels: data.stores.map(
                        store => "Store " + store
                    ),

                    datasets: [{

                        label: "Predicted Sales",

                        data: data.store_sales,

                        backgroundColor: "rgba(54, 162, 235, 0.75)",

                        hoverBackgroundColor: "#2563eb",

                        borderColor: "#2563eb",

                        borderWidth: 1,

                        borderRadius: 6,

                        maxBarThickness: 55

                    }]

                },

                options: {

                    responsive: true,

                    maintainAspectRatio: false,

                    animation: {
                        duration: 700
                    },

                    plugins: {

                        legend: {
                            display: true,
                            position: "top"
                        },

                        tooltip: {

                            callbacks: {

                                label: function(context) {

                                    return " Predicted Sales: " +
                                        formatSales(context.parsed.y) +
                                        " units";

                                }

                            }

                        }

                    },

                    scales: {

                        x: {

                            title: {
                                display: true,
                                text: "Stores"
                            }

                        },

                        y: {

                            beginAtZero: true,

                            title: {
                                display: true,
                                text: "Predicted Sales (Units)"
                            },

                            ticks: {

                                callback: function(value) {
                                    return formatSales(value);
                                }

                            }

                        }

                    }

                }

            });

        })

        .catch(error => {

            console.error("Store Chart Error:", error);

        });

}


// =====================================
// 3. TOP 10 PRODUCTS CHART
// =====================================

function loadProductChart() {

    fetch(getBreakdownURL())

        .then(response => {

            if (!response.ok) {
                throw new Error("Unable to load product data");
            }

            return response.json();

        })

        .then(data => {

            if (productChart) {
                productChart.destroy();
            }

            const ctx = document
                .getElementById("productChart")
                .getContext("2d");

            productChart = new Chart(ctx, {

                type: "bar",

                data: {

                    labels: data.products.map(
                        item => "Product " + item
                    ),

                    datasets: [{

                        label: "Predicted Demand",

                        data: data.product_sales,

                        backgroundColor: "rgba(54, 162, 235, 0.75)",

                        hoverBackgroundColor: "#2563eb",

                        borderColor: "#2563eb",

                        borderWidth: 1,

                        borderRadius: 5,

                        barThickness: 14

                    }]

                },

                options: {

                    responsive: true,

                    maintainAspectRatio: false,

                    indexAxis: "y",

                    animation: {
                        duration: 700
                    },

                    plugins: {

                        legend: {
                            display: true,
                            position: "top"
                        },

                        tooltip: {

                            callbacks: {

                                label: function(context) {

                                    return " Predicted Demand: " +
                                        formatSales(context.parsed.x) +
                                        " units";

                                }

                            }

                        }

                    },

                    scales: {

                        x: {

                            beginAtZero: true,

                            title: {
                                display: true,
                                text: "Predicted Sales (Units)"
                            },

                            ticks: {

                                callback: function(value) {
                                    return formatSales(value);
                                }

                            }

                        },

                        y: {

                            title: {
                                display: true,
                                text: "Products"
                            }

                        }

                    }

                }

            });

        })

        .catch(error => {

            console.error("Product Chart Error:", error);

        });

}


// =====================================
// 4. UPDATE KPI CARDS
// =====================================

function updateForecastSummary() {

    const filters = getFilterValues();

    const params = new URLSearchParams({
        store: filters.store,
        item: filters.item,
        days: filters.days
    });

    fetch(`/api/forecast-summary?${params.toString()}`)

        .then(response => {

            if (!response.ok) {
                throw new Error("Unable to load forecast summary");
            }

            return response.json();

        })

        .then(data => {

            document.getElementById("totalForecastSales").textContent =
                Number(data.total_sales).toLocaleString("en-IN", {
                    minimumFractionDigits: 2,
                    maximumFractionDigits: 2
                });

            document.getElementById("highestStore").textContent =
                data.highest_store === null
                    ? "No data"
                    : "Store " + data.highest_store;

            document.getElementById("highestProduct").textContent =
                data.highest_product === null
                    ? "No data"
                    : "Product " + data.highest_product;

            document.getElementById("selectedPeriod").textContent =
                data.days + "-day forecast";

        })

        .catch(error => {

            console.error("Summary Error:", error);

        });

}


// =====================================
// 5. APPLY FILTERS
// =====================================

function applyFilters() {

    updateForecastChart();

    updateForecastSummary();

    loadStoreChart();

    loadProductChart();

    loadComparisonChart();

    loadForecastInsights();

    updateDownloadLink();

}


// =====================================
// 6. INITIALIZE DASHBOARD
// =====================================

document.addEventListener("DOMContentLoaded", function() {

    // Load all dashboard data

    updateForecastChart();

    updateForecastSummary();

    loadStoreChart();

    loadProductChart();

    loadComparisonChart();

    loadForecastInsights();

    updateDownloadLink();


    // Filter event listeners

    document
        .getElementById("storeFilter")
        .addEventListener("change", applyFilters);

    document
        .getElementById("itemFilter")
        .addEventListener("change", applyFilters);

    document
        .getElementById("forecastDays")
        .addEventListener("change", applyFilters);

});

// =====================================
// 8. ACTUAL VS FORECAST CHART
// =====================================

let comparisonChart = null;

function loadComparisonChart() {

    const filters = getFilterValues();

    const params = new URLSearchParams({
        store: filters.store,
        item: filters.item
    });

    fetch(`/api/actual-vs-forecast?${params.toString()}`)

        .then(response => {

            if (!response.ok) {
                throw new Error("Unable to load comparison data");
            }

            return response.json();

        })

        .then(data => {

            if (comparisonChart) {
                comparisonChart.destroy();
            }

            const ctx = document
                .getElementById("comparisonChart")
                .getContext("2d");

            comparisonChart = new Chart(ctx, {

                type: "bar",

                data: {

                    labels: data.labels,

                    datasets: [

                        {
                            label: "Actual Sales (2017)",

                            data: data.actual_sales,

                            backgroundColor: "rgba(54, 162, 235, 0.75)",

                            borderColor: "#2563eb",

                            borderWidth: 1,

                            borderRadius: 5
                        },

                        {
                            label: "Forecast Sales (2018)",

                            data: data.forecast_sales,

                            backgroundColor: "rgba(34, 197, 94, 0.75)",

                            borderColor: "#16a34a",

                            borderWidth: 1,

                            borderRadius: 5
                        }

                    ]

                },

                options: {

                    responsive: true,

                    maintainAspectRatio: false,

                    interaction: {
                        mode: "index",
                        intersect: false
                    },

                    plugins: {

                        legend: {
                            display: true,
                            position: "top"
                        },

                        tooltip: {

                            callbacks: {

                                label: function(context) {

                                    return context.dataset.label + ": " +
                                        formatSales(context.parsed.y) +
                                        " units";

                                }

                            }

                        }

                    },

                    scales: {

                        x: {

                            title: {
                                display: true,
                                text: "Months"
                            }

                        },

                        y: {

                            beginAtZero: true,

                            title: {
                                display: true,
                                text: "Sales (Units)"
                            },

                            ticks: {

                                callback: function(value) {
                                    return formatSales(value);
                                }

                            }

                        }

                    }

                }

            });

        })

        .catch(error => {

            console.error("Comparison Chart Error:", error);

        });

}


// =====================================
// 9. FORECAST INSIGHTS
// =====================================

function loadForecastInsights() {

    const filters = getFilterValues();

    const params = new URLSearchParams({
        store: filters.store,
        item: filters.item,
        days: filters.days
    });

    fetch(`/api/forecast-insights?${params.toString()}`)

        .then(response => {

            if (!response.ok) {
                throw new Error("Unable to load forecast insights");
            }

            return response.json();

        })

        .then(data => {

            document.getElementById("insightMonth").textContent =
                data.highest_month;

            document.getElementById("insightStore").textContent =
                data.highest_store === "No data"
                    ? "No data"
                    : "Store " + data.highest_store;

            document.getElementById("insightProduct").textContent =
                data.highest_product === "No data"
                    ? "No data"
                    : "Product " + data.highest_product;

            const changeElement =
                document.getElementById("insightChange");

            if (data.sales_change === null) {

                changeElement.textContent = "N/A";

            } else {

                const change = Number(data.sales_change);

                changeElement.textContent =
                    (change > 0 ? "+" : "") + change.toFixed(2) + "%";

            }

        })

        .catch(error => {

            console.error("Forecast Insights Error:", error);

        });

}


function updateDownloadLink() {

    const filters = getFilterValues();

    const params = new URLSearchParams({
        store: filters.store,
        item: filters.item,
        days: filters.days
    });

    document.getElementById("downloadBtn").href =
        `/download?${params.toString()}`;
}
