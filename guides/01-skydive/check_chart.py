"""Check the cached chart values in a saved copy of the EP.01 exercise."""

import argparse
import re
from decimal import Decimal, InvalidOperation
from xml.etree import ElementTree as ET
from zipfile import BadZipFile, ZipFile

NS = {"c": "http://schemas.openxmlformats.org/drawingml/2006/chart"}
EXPECTED = [("Mon", 2), ("Tue", 4), ("Wed", 6)]


def points(series, path, lang):
    cache = series.find(path, NS)
    if cache is None:
        raise ValueError(
            "No chart cache. Use Edit Data in PowerPoint."
            if lang == "en" else "缺少图表缓存，请在 PowerPoint 的「编辑数据」里核对。"
        )
    items = cache.findall("c:pt", NS)
    count = cache.find("c:ptCount", NS)
    if len(items) != 3 or count is None or count.get("val") != "3":
        raise ValueError(
            "Expected three points. Check the range A1:B4."
            if lang == "en" else "本练习需要三个数据点，请检查数据范围 A1:B4。"
        )
    values = {item.get("idx"): item.findtext("c:v", namespaces=NS) for item in items}
    if set(values) != {"0", "1", "2"} or not all(values.values()):
        raise ValueError(
            "Missing or duplicate points. Check the source cells."
            if lang == "en" else "数据点缺失或重复，请检查原表。"
        )
    return [values[str(i)] for i in range(3)]


def read_cache(filename, lang):
    with ZipFile(filename) as deck:
        charts = [f for f in deck.infolist() if re.fullmatch(r"ppt/charts/chart\d+\.xml", f.filename)]
        if len(charts) != 1 or charts[0].file_size > 2_000_000:
            raise ValueError(
                "Use a single small chart for this exercise."
                if lang == "en" else "仅支持本练习的单张小图表。"
            )
        root = ET.fromstring(deck.read(charts[0]))
    series = root.findall(".//c:ser", NS)
    if len(series) != 1 or root.find(".//c:barChart/c:ser", NS) is None:
        raise ValueError(
            "Use a column chart with a single data series."
            if lang == "en" else "请使用只有一个数据系列的柱形图。"
        )
    days = points(series[0], "c:cat/c:strRef/c:strCache", lang)
    numbers = points(series[0], "c:val/c:numRef/c:numCache", lang)
    return list(zip(days, (Decimal(n) for n in numbers)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lang", choices=("zh", "en"), default="zh", help="Output language / 输出语言")
    parser.add_argument("pptx", help="Saved exercise copy / 本练习另存的 .pptx 副本")
    args = parser.parse_args()
    try:
        actual = read_cache(args.pptx, args.lang)
        for row, (observed, expected) in enumerate(zip(actual, EXPECTED), start=2):
            if observed != expected:
                want = f"{expected[0]}={expected[1]}"
                got = f"{observed[0]}={observed[1]}"
                if args.lang == "en":
                    print(f"DIFF  Row {row} expected {want}, found {got} in the cache")
                else:
                    print(f"DIFF  第 {row} 行应为 {want}，缓存为 {got}")
        if actual != EXPECTED:
            return 1
    except (OSError, BadZipFile, ET.ParseError, InvalidOperation, ValueError, RuntimeError) as exc:
        if args.lang == "en":
            parser.error(f"Could not verify the chart cache. Check manually. {exc}")
        parser.error(f"无法核对图表缓存，请手动检查。{exc}")
    print("OK  Mon=2  Tue=4  Wed=6")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
