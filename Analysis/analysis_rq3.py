import plotly.express as px

from .data_modelling import C as CARBON_INTENSITY, R as RENEWABLE_SHARE


# Interactive scatter plot for RQ3 — Renewable share and carbon intensity
def plot_RQ3_carbon_intensity(
    data,
    year
):

    # Show one observation per country for the selected year.
    selected_year = data[data["year"] == year]

    fig = px.scatter(
        selected_year,
        x=RENEWABLE_SHARE,
        y=CARBON_INTENSITY,
        text="iso_code",
        hover_name="country",
        range_x=[-3, 103],
        labels={
            RENEWABLE_SHARE: "Renewable share (%)",
            CARBON_INTENSITY: "Carbon intensity (gCO₂e/kWh)"
        },
        title=f"Generation and emissions intensity · {year}"
    )

    fig.update_traces(
        textposition="top center",
        marker_size=10,
        cliponaxis=False
    )

    fig.update_layout(
        template="plotly_white"
    )

    return fig


# Interactive line chart for RQ3 — Annual cross-country Pearson correlation
def plot_RQ3_correlation_trend(
    correlations,
    year
):

    fig = px.line(
        correlations,
        x="year",
        y="Pearson r",
        markers=True,
        range_y=[-1.08, 1.08],
        title="Cross-country correlation by year"
    )

    # Mark the scatter plot year and the zero-correlation baseline.
    fig.add_vline(
        x=year,
        line_dash="dot"
    )

    fig.add_hline(
        y=0,
        line_color="gray"
    )

    fig.update_layout(
        template="plotly_white"
    )

    return fig


def figures(data, correlations, year):
    """Return both figures in the order expected by main.py."""
    carbon_intensity = plot_RQ3_carbon_intensity(data, year)
    correlation_trend = plot_RQ3_correlation_trend(correlations, year)

    return carbon_intensity, correlation_trend
