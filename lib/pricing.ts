export interface PriceTier {
  minQuantity: number;
  discount: number; // 0.1 表示 10% off
}

/**
 * 计算 B2B 阶梯定价
 * @param basePrice 基础单价
 * @param quantity 订购数量
 * @param tiers 阶梯策略（按数量降序排列）
 */
export function calculatePrice(
  basePrice: number,
  quantity: number,
  tiers: PriceTier[]
) {
  // 按数量从大到小排序，确保匹配到最高级别的折扣
  const sortedTiers = [...tiers].sort((a, b) => b.minQuantity - a.minQuantity);
  
  const activeTier = sortedTiers.find((tier) => quantity >= tier.minQuantity);
  const discount = activeTier ? activeTier.discount : 0;
  
  const unitPrice = basePrice * (1 - discount);
  const totalPrice = unitPrice * quantity;

  return {
    unitPrice: parseFloat(unitPrice.toFixed(2)),
    totalPrice: parseFloat(totalPrice.toFixed(2)),
    discountApplied: (discount * 100).toFixed(0) + "%",
  };
}
