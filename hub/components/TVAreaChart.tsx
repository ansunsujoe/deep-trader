"use client";

import { AreaSeries } from "lightweight-charts";
import { useEffect, useRef } from "react";

export default function TVAreaChart() {
    const containerRef = useRef<HTMLDivElement>(null);

    useEffect(() => {
        let chart: any;

        (async () => {
            const { createChart } = await import("lightweight-charts");

            chart = createChart(containerRef.current!, {
                width: containerRef.current!.clientWidth,
                height: containerRef.current!.clientHeight,
                layout: {
                    background: { color: "#000000" },     // chart background
                    textColor: "#c9d1d9",                 // axis labels, legend, etc.
                },
                grid: {
                    vertLines: { color: "rgba(255,255,255,0.2)" },
                    horzLines: { color: "rgba(255,255,255,0.2)" },
                },
            });
            console.log(chart)

            const area = chart.addSeries(AreaSeries, {
                topColor: "rgba(255, 186, 0, 0.6)",
                bottomColor: "rgba(255, 186, 0, 0.05)",
                lineColor: "rgba(255, 186, 0, 1)",
                lineWidth: 2,
            });

            area.setData([
                { time: "2025-01-18", value: 150 },
                { time: "2025-01-19", value: 155 },
                { time: "2025-01-20", value: 152 },
                { time: "2025-01-21", value: 158 },
                { time: "2025-01-22", value: 162 },
                { time: "2025-01-23", value: 155 },
                { time: "2025-01-24", value: 152 },
                { time: "2025-01-25", value: 158 },
                { time: "2025-01-26", value: 162 },
            ]);
            chart.timeScale().fitContent();
        })();

        return () => chart?.remove();
    }, []);

    return <div ref={containerRef} className="w-full h-full" />;
}
