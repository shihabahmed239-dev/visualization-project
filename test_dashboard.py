import main as m
from plotly.io import to_json

def test_dashboard():
    client = m.app.server.test_client()
    for path in ["/", "/_dash-layout", "/_dash-dependencies"]:
        assert client.get(path).status_code == 200
    for selected in [[], m.countries[:7]]:
        values = dict(years=[2021,2025], countries=selected, reference="Denmark",
                      focus=2025, k=4, source="Renewables")
        for key, cb in m.app.callback_map.items():
            def inputs(tag):
                return [dict(o, value=values[o["id"]]) for o in cb[tag]]
            response = client.post("/_dash-update-component", json=dict(
                output=key, outputs=[o.to_dict() for o in cb["output"]],
                inputs=inputs("inputs"), state=inputs("state"), changedPropIds=["countries.value"]))
            assert response.status_code == 200
            if "score.children" in key:
                assert b"Statistical summary" in response.data
                assert b"Cluster averages and members" in response.data
                assert b"Median" in response.data
    assert len(m.data) == 972
    for years, selected in [([2021,2025], []), ([1990,2025],m.countries[:6]),
                            ([2001,2001],["Denmark"]), ([2010,2015],["Poland","France"])]:
        ref = m.references(selected, "Denmark")[1]
        focus = m.focus_options(years, 2025)[1]
        for source in ["Renewables", "Fossil fuels"]:
            result = m.overview(years, selected, source)
            assert len(result[1].data[0].locations) == len(selected or m.countries)
            for fig in result[1:5]:
                to_json(fig)
        for fig in m.relationship(years,selected,focus)[1:]:
            to_json(fig)
        cluster = m.clustering(years, selected, 4, ref)
        if len(selected or m.countries) > 4:
            assert cluster[1] == {}, cluster[0]
            for fig in cluster[2:]:
                to_json(fig)
        else:
            assert cluster[1]["display"] == "none"

if __name__ == "__main__":
    test_dashboard()
    print("Dashboard checks passed")
