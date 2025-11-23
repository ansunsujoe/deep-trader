"use client";
import { useEffect, useRef } from "react";

export default function CandlestickBackground() {
    const canvasRef = useRef<HTMLCanvasElement>(null);

    useEffect(() => {
        const canvas = canvasRef.current!;
        const ctx = canvas.getContext("2d")!;
        let w = (canvas.width = window.innerWidth);
        let h = (canvas.height = window.innerHeight);

        const resize = () => {
            w = canvas.width = window.innerWidth;
            h = canvas.height = window.innerHeight;
            draw();
        };
        window.addEventListener("resize", resize);

        // Generate OHLC candles with bearish bias
        const generatePriceSeries = (num: number) => {
            const prices = [];
            let base = h * 0.75;

            for (let i = 0; i < num; i++) {
                // Upward drift
                base -= Math.random() * 8;

                // 70% bearish probability
                const isBearish = Math.random() < 0.5;

                // Base open price
                const open = base + (Math.random() * 40 - 20);

                let close;
                if (isBearish) {
                    // Close LOWER than open
                    close = open - (15 + Math.random() * 60);
                } else {
                    // Close HIGHER than open
                    close = open + (20 + Math.random() * 10);

                    // Boost bullish upward pressure
                    base -= Math.random() * 8;
                }

                // Now derive correct high/low
                const bodyHigh = Math.max(open, close);
                const bodyLow = Math.min(open, close);

                const high = bodyHigh + Math.random() * 20;
                const low = bodyLow - Math.random() * 20;

                prices.push({ open, close, high, low });
            }

            return prices;
        };

        const drawCandles = () => {
            const candleWidth = 20;
            const gap = 14;
            const total = Math.floor(w / (candleWidth + gap));
            const prices = generatePriceSeries(total);

            for (let i = 0; i < total; i++) {
                const { open, close, high, low } = prices[i];
                const x = i * (candleWidth + gap);

                const bullish = close > open;

                const color = bullish
                    ? "rgba(0, 220, 130, 0.9)"   // green
                    : "rgba(220, 60, 80, 0.9)"; // red

                // wick
                ctx.beginPath();
                ctx.strokeStyle = color;
                ctx.lineWidth = 4;
                ctx.moveTo(x + candleWidth / 2, high);
                ctx.lineTo(x + candleWidth / 2, low);
                ctx.stroke();

                // body
                const bodyTop = Math.min(open, close);
                const bodyHeight = Math.abs(close - open);

                ctx.fillStyle = color;
                ctx.fillRect(x, bodyTop, candleWidth, bodyHeight);
            }
        };

        const draw = () => {
            ctx.clearRect(0, 0, w, h);

            ctx.fillStyle = "rgba(0,0,0,0)";
            ctx.fillRect(0, 0, w, h);

            drawCandles();
        };

        draw();
        return () => window.removeEventListener("resize", resize);
    }, []);

    return (
        <canvas
            ref={canvasRef}
            style={{
                position: "absolute",
                top: 0,
                left: 0,
                width: "100%",
                height: "100%",
                zIndex: -1
            }}
        />
    );
}
