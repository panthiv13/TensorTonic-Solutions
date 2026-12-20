def gpu_occupancy(threads_per_block, registers_per_thread, shared_mem_per_block,
                  max_threads_per_sm, max_warps_per_sm, max_blocks_per_sm,
                  max_registers_per_sm, max_shared_mem_per_sm, warp_size=32):
    """
    Returns: dictionary containing resident blocks, resident warps, and occupancy
    """

    # Step 1: Calculate warps and effective threads
    warps = (threads_per_block + warp_size - 1) // warp_size
    threads = warps * warp_size

    # Step 2: Calculate how many blocks each resource allows
    thread_blocks = max_threads_per_sm // threads
    warp_blocks = max_warps_per_sm // warps

    register_blocks = max_blocks_per_sm
    if registers_per_thread > 0:
        register_blocks = max_registers_per_sm // (registers_per_thread * threads)

    memory_blocks = max_blocks_per_sm
    if shared_mem_per_block > 0:
        memory_blocks = max_shared_mem_per_sm // shared_mem_per_block

    # Step 3: Find the smallest limit
    blocks = min(
        thread_blocks,
        warp_blocks,
        register_blocks,
        memory_blocks,
        max_blocks_per_sm
    )

    # Step 4: Calculate occupancy
    resident_warps = blocks * warps
    occupancy = resident_warps / max_warps_per_sm

    return {
        "blocks_per_sm": blocks,
        "resident_warps": resident_warps,
        "occupancy": occupancy
    }

pass 