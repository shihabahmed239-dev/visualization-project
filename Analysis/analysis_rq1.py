import plotly.express as px

from .data_modelling import R as RENEWABLE_SHARE


# Interactive map for RQ1 — Mean annual renewable share by country
def plot_RQ1_renewable_map(data):

    # Keep the colour scale fixed when the user changes countries or years.
    fig = px.choropleth(
        data,
        locations="iso_code",
        color=RENEWABLE_SHARE,
        hover_name="country",
        scope="europe",
        range_color=(0, 100),
        color_continuous_scale="Teal",
        labels={
            RENEWABLE_SHARE: "Renewable %"
        },
        title="Mean annual renewable share"
    )

    fig.update_geos(
        lataxis_range=[33, 72],
        lonaxis_range=[-14, 36],
        projection_type="mercator"
    )

    fig.update_layout(
        template="plotly_white",
        height=600
    )

    return fig


# Interactive bar chart for RQ1 — Countries ranked by renewable share
def plot_RQ1_country_ranking(data):

    # The modelling function supplies countries in ascending order.
    fig = px.bar(
        data,
        x=RENEWABLE_SHARE,
        y="country",
        orientation="h",
        range_x=[0, 100],
        color_discrete_sequence=["#087f78"],
        labels={
            RENEWABLE_SHARE: "Renewable share (%)",
            "country": ""
        },
        title="Country ranking",
        text_auto=".1f"
    )

    fig.update_layout(
        template="plotly_white",
        height=600
    )

    return fig


def figures(data):
    """Return both figures in the order expected by main.py."""
    renewable_map = plot_RQ1_renewable_map(data)
    country_ranking = plot_RQ1_country_ranking(data)

    return renewable_map, country_ranking
