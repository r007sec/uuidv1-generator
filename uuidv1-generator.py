import datetime
import uuid

# --- USER INPUT SECTION ---
def get_user_input():
    """Get Node ID and Clock Sequence from user."""
    print("=" * 60)
    print("UUIDv1 VOUCHER GENERATOR")
    print("=" * 60)
    
    # Get Node ID
    print("\n🔧 Enter the NODE ID (last 12 hex digits of UUID):")
    print("   Example: 026ccdf7d769")
    while True:
        node_id_str = input("   Node ID: ").strip().lower()
        try:
            # Remove any colons or dashes if present
            node_id_str = node_id_str.replace(':', '').replace('-', '')
            
            if len(node_id_str) != 12:
                print(f"   ❌ Error: Node ID must be 12 hex characters, got {len(node_id_str)}")
                continue
                
            NODE_ID_INT = int(node_id_str, 16)
            print(f"   ✅ Valid: 0x{node_id_str} = {NODE_ID_INT}")
            break
        except ValueError:
            print("   ❌ Error: Invalid hex format. Use only 0-9, a-f")
    
    # Get Clock Sequence
    print("\n⏰ Enter the CLOCK SEQUENCE (from UUID decoder or as hex):")
    print("   Example: ac99 or 11417")
    while True:
        clock_seq_str = input("   Clock Sequence: ").strip().lower()
        try:
            # If it looks like hex (contains a-f)
            if any(c in clock_seq_str for c in 'abcdef'):
                if len(clock_seq_str) != 4:
                    print(f"   ❌ Error: Hex clock seq must be 4 characters, got {len(clock_seq_str)}")
                    continue
                clock_seq_hex = int(clock_seq_str, 16)
                # Check if it has variant bits (0x8000)
                if clock_seq_hex & 0x8000:
                    CLOCK_SEQ = clock_seq_hex - 0x8000
                else:
                    CLOCK_SEQ = clock_seq_hex
            else:
                # Assume it's decimal
                CLOCK_SEQ = int(clock_seq_str)
                
            print(f"   ✅ Valid: {CLOCK_SEQ} (hex: 0x{CLOCK_SEQ:04x})")
            break
        except ValueError:
            print("   ❌ Error: Invalid number format")
    
    return NODE_ID_INT, CLOCK_SEQ

def get_time_range():
    """Get time range from user."""
    print("\n📅 Enter the TIME RANGE for voucher generation:")
    print("   (All times in UTC)")
    
    # Default values
    default_year = 2025
    default_month = 11
    default_day = 20
    
    # Get date
    print(f"\n   Default date: {default_year}-{default_month:02d}-{default_day:02d}")
    change_date = input("   Change date? (y/n): ").strip().lower()
    
    if change_date == 'y':
        while True:
            try:
                year = int(input("   Year (YYYY): "))
                month = int(input("   Month (1-12): "))
                day = int(input("   Day (1-31): "))
                # Basic validation
                datetime.datetime(year, month, day)
                break
            except ValueError:
                print("   ❌ Invalid date. Try again.")
    else:
        year, month, day = default_year, default_month, default_day
    
    # Get start time
    print(f"\n   Start Time (24-hour format):")
    while True:
        try:
            start_hour = int(input("   Hour (0-23): "))
            start_minute = int(input("   Minute (0-59): "))
            if 0 <= start_hour <= 23 and 0 <= start_minute <= 59:
                break
            print("   ❌ Invalid time. Try again.")
        except ValueError:
            print("   ❌ Invalid number. Try again.")
    
    # Get end time
    print(f"\n   End Time (24-hour format):")
    while True:
        try:
            end_hour = int(input("   Hour (0-23): "))
            end_minute = int(input("   Minute (0-59): "))
            if 0 <= end_hour <= 23 and 0 <= end_minute <= 59:
                # Check if end time is after start time
                start_dt = datetime.datetime(year, month, day, start_hour, start_minute, 0, tzinfo=datetime.timezone.utc)
                end_dt = datetime.datetime(year, month, day, end_hour, end_minute, 0, tzinfo=datetime.timezone.utc)
                if end_dt > start_dt:
                    break
                print("   ❌ End time must be after start time.")
            else:
                print("   ❌ Invalid time. Try again.")
        except ValueError:
            print("   ❌ Invalid number. Try again.")
    
    return start_dt, end_dt

def generate_uuid_v1(timestamp_dt, node_id, clock_seq):
    """Generate a UUID version 1 for given timestamp."""
    UUID_EPOCH_OFFSET = 12219292800
    
    unix_timestamp = timestamp_dt.timestamp()
    uuid_time = int((unix_timestamp + UUID_EPOCH_OFFSET) * 10000000)

    # Decompose the 60-bit time value
    time_low = uuid_time & 0xFFFFFFFF
    time_mid = (uuid_time >> 32) & 0xFFFF
    time_high = (uuid_time >> 48) & 0x0FFF
    
    # Add Version 1 (0x1)
    time_high_and_version = time_high | 0x1000

    # Reconstruct the 128-bit integer
    int_uuid = (time_low << 96) | \
               (time_mid << 80) | \
               (time_high_and_version << 64) | \
               ((0x8000 | clock_seq) << 48) | \
               node_id

    return uuid.UUID(int=int_uuid)

def main():
    # Get user inputs
    NODE_ID_INT, CLOCK_SEQ = get_user_input()
    start_dt, end_dt = get_time_range()
    
    # Create output filename based on inputs
    filename_date = start_dt.strftime("%Y%m%d")
    filename_time = f"{start_dt.hour:02d}{start_dt.minute:02d}-{end_dt.hour:02d}{end_dt.minute:02d}"
    OUTPUT_FILENAME = f"vouchers_{filename_date}_{filename_time}.txt"
    
    print("\n" + "=" * 60)
    print("⚙️  GENERATION SETTINGS:")
    print(f"   Node ID:       0x{NODE_ID_INT:012x}")
    print(f"   Clock Seq:     {CLOCK_SEQ} (0x{CLOCK_SEQ:04x})")
    print(f"   Time Range:    {start_dt.strftime('%Y-%m-%d %H:%M UTC')}")
    print(f"                  to {end_dt.strftime('%Y-%m-%d %H:%M UTC')}")
    print(f"   Output File:   {OUTPUT_FILENAME}")
    print("=" * 60)
    
    # Confirm generation
    confirm = input("\n✅ Start generation? (y/n): ").strip().lower()
    if confirm != 'y':
        print("Generation cancelled.")
        return
    
    # Generate UUIDs
    current_dt = start_dt
    generated_count = 0
    
    with open(OUTPUT_FILENAME, 'w') as f:
        # Write header
        f.write(f"UUIDv1 Vouchers\n")
        f.write(f"Generated: {datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')}\n")
        f.write(f"Node ID: 0x{NODE_ID_INT:012x}\n")
        f.write(f"Clock Sequence: {CLOCK_SEQ} (0x{CLOCK_SEQ:04x})\n")
        f.write(f"Time Range: {start_dt.strftime('%Y-%m-%d %H:%M:%S UTC')} to {end_dt.strftime('%Y-%m-%d %H:%M:%S UTC')}\n")
        f.write("=" * 60 + "\n\n")
        
        print(f"\n📝 Generating vouchers...")
        print("-" * 40)
        
        while current_dt <= end_dt:
            generated_uuid = generate_uuid_v1(current_dt, NODE_ID_INT, CLOCK_SEQ)
            
            # Format: [YYYY-MM-DD HH:MM] UUID
            output_line = f"[{current_dt.strftime('%Y-%m-%d %H:%M')}] {generated_uuid}\n"
            f.write(output_line)
            
            generated_count += 1
            
            # Show progress
            if generated_count % 15 == 0:
                print(f"   Generated {generated_count} vouchers...")
                print(f"   Latest: {current_dt.strftime('%H:%M')} → {generated_uuid}")
            
            current_dt += datetime.timedelta(minutes=1)
    
    print("\n" + "=" * 60)
    print(f"✅ GENERATION COMPLETE!")
    print(f"   Total vouchers: {generated_count}")
    print(f"   Saved to: {OUTPUT_FILENAME}")
    print("=" * 60)
    
    # Show sample from file
    print(f"\n📄 Sample from output file:")
    print("-" * 40)
    try:
        with open(OUTPUT_FILENAME, 'r') as f:
            lines = f.readlines()
            # Show first 3 and last 3 vouchers
            for i in range(min(3, len(lines))):
                if i >= 5:  # Skip header lines
                    print(f"   {lines[i].strip()}")
            if len(lines) > 6:
                print("   ...")
                for i in range(max(5, len(lines)-3), len(lines)):
                    print(f"   {lines[i].strip()}")
    except:
        print("   (Could not read sample)")

if __name__ == "__main__":
    main()