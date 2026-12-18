export const CATEGORIES = [
  { slug: 'mianshi-huashu', search: '面试离职原因怎么说、期望薪资怎么回答、缺点怎么答', name: '面试通关', desc: '离职原因、期望薪资、缺点怎么答——面试官爱听的人话模板' },
  { slug: 'tanxin-tiaocao', search: 'offer总包怎么比、谈薪话术、跳槽背调避坑', name: '跳槽算账', desc: 'offer 怎么比、谈薪怎么开口、背调和交接避坑' },
  { slug: 'xiaozhao', search: '双非进大厂、第一学历、实习转正、校招准备', name: '校招计划', desc: '第一学历、双非进大厂、实习转正的实在路子' },
  { slug: 'suanfa', search: '算法题解、LeetCode每日一题、Python C++代码', name: '每日一题', desc: '一道题讲透，Python 和 C++ 双代码' },
  { slug: 'ai-ganhuo', search: 'Claude Code用法、Cursor实测、AI编程工具、Agent搭建、提示词技巧', name: 'AI实战', desc: 'AI编程工具实测、Claude Code/Cursor用法、Agent、提示词技巧、AI面试题' },
  { slug: 'zhichang-qingdan', search: '被裁赔偿怎么算、竞业协议、年终奖、离职清单', name: '打工避坑', desc: '被裁赔偿、竞业协议、年终奖——签字前逐项打勾的清单' },
] as const;

export type CategorySlug = (typeof CATEGORIES)[number]['slug'];

export function categoryName(slug: string): string {
  return CATEGORIES.find((c) => c.slug === slug)?.name ?? slug;
}
