NAME = "Места-кандидаты рядом с медицинскими учреждениями"
MIN_MED = 1

def extension(cells, targets, city):
    gap = cells[(cells["потенциал"] > 0) & ~cells["вне диапазона"]].copy()
    near = gap[gap["медицина (окрестность)"] >= MIN_MED]
    layer = near.nlargest(10, "потенциал")[["потенциал", "ожидаемое", "объектов темы", "медицина (окрестность)", "geometry"]]
    table = layer.drop(columns="geometry").round(2).reset_index(drop=True)
    share = 100 * len(near) / max(len(gap), 1)
    return {"name": NAME, "layer": layer, "column": "потенциал", "table": table,
            "text": f"{city}: {len(near)} из {len(gap)} ячеек с положительным потенциалом ({share:.1f} %) имеют медицинские учреждения в окрестности."}
