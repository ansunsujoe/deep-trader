'use client';

import TVAreaChart from "@/components/TVAreaChart";
import "./globals.css";
import TopNavBar from "@/components/TopNavBar";
import { ActionIcon } from "@mantine/core";
import { IconRefresh } from "@tabler/icons-react";


export default function Home() {
  return (
    <div className="h-screen">
      <div className="flex flex-col h-full">
        <TopNavBar />
        <div className="flex-1 min-h-0">
          <div className="flex p-8 pr-7 h-full">
            <div className="flex-1">
              <TVAreaChart></TVAreaChart>
            </div>
            <div className="w-[450px] ml-6">
              <div className="border-amber-400 bg-amber-400/5 border items-center p-4">
                <p className="text-xs text-amber-400 font-black">YOUR PORTFOLIO</p>
                <div className="flex justify-between items-center mt-1">
                  <p className="text-amber-400 text-3xl">$300,000</p>
                  <p className="text-amber-400 ml-3">+1.37%</p>
                </div>
              </div>
              <div className="bg-amber-400 text-white flex justify-between items-center p-2 mt-5">
                <p className="font-bold ml-2 text-black text-lg">Order History</p>
                <ActionIcon variant="filled" className="bg-black hover:bg-black text-amber-400 hover:text-amber-400">
                  <IconRefresh style={{ width: '80%', height: '80%' }} stroke={2} />
                </ActionIcon>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
