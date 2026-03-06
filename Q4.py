def allocate_hour(hour, demand, sources):
    remaining_demand = demand.copy()
    allocation = {district: {"Solar": 0, "Hydro": 0, "Diesel": 0} 
                  for district in demand}
    
    total_cost = 0
    
    # Filter available sources
    available_sources = [s for s in sources if hour in s["available"]]
    
    # Greedy: sort by cost
    available_sources.sort(key=lambda x: x["cost"])
    
    for source in available_sources:
        remaining_capacity = source["capacity"]
        
        for district in remaining_demand:
            if remaining_capacity <= 0:
                break
                
            demand_value = remaining_demand[district]
            if demand_value > 0:
                allocation_amount = min(demand_value, remaining_capacity)
                allocation[district][source["type"]] += allocation_amount
                remaining_demand[district] -= allocation_amount
                remaining_capacity -= allocation_amount
                total_cost += allocation_amount * source["cost"]
    
    return allocation, total_cost