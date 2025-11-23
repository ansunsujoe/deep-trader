"use client";

import { IconBuildingBank, IconInfoCircle, IconSettings } from "@tabler/icons-react";
import Link from "next/link";
import { ActionIcon, Center, Group } from "@mantine/core";

export default function TopNavBar() {

  return (
    <div className="sticky top-0 z-50 ml-2 mr-5">
      <div className="flex justify-between bg-black text-white p-2">
        <div className="flex items-center ml-3">
          <Center><IconBuildingBank /></Center>
          <Link href="/">
            <div className="flex items-center ml-2 mt-3.5 mb-3">
              <Center><p className="text-2xl font-bold text-white ml-1">DEEP TRADER</p></Center>
            </div>
          </Link>
        </div>
        <Group justify="center" gap={10}>
          <p className="font-bold text-white mr-2">PPO V1</p>
          <ActionIcon variant="filled" className="bg-amber-400 hover:bg-amber-400 text-black hover:text-black">
            <IconSettings style={{ width: '70%', height: '70%' }} stroke={2} />
          </ActionIcon>
          <ActionIcon variant="filled" className="bg-amber-400 hover:bg-amber-400 text-black hover:text-black">
            <IconInfoCircle style={{ width: '70%', height: '70%' }} stroke={2} />
          </ActionIcon>
        </Group>
      </div>
    </div>
  )

}