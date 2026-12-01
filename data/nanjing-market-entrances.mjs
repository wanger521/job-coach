// access 表示整合方式。manual 供用户打开，collector 另有配套的 Python 来源。
export const nanjingMarketEntrances = [
  {
    name: '南京市人社局 · 高校毕业生等重点群体招聘会',
    url: 'https://rsj.nanjing.gov.cn/njsrlzyhshbzj/214/252/index_17435.html',
    description: '打开对应月份的招聘活动安排表，下载附件查看场次、时间和地点。求职时再向参会企业确认具体岗位的工作城市。',
    coverage: '南京招聘活动',
    access: 'manual',
    exampleUrl: 'https://rsj.nanjing.gov.cn/njsrlzyhshbzj/202611/t20261106_6033995.html',
  },
  {
    name: '就在江苏 · 公共就业服务',
    url: 'https://www.js365job.com/',
    description: '面向社会求职者和高校毕业生，可按南京市查找岗位。手机端可从“南京市人才服务中心”微信服务号的“求职招聘”进入“南京直聘”专区。',
    guideUrl: 'https://rsj.nanjing.gov.cn/zxzx/xwdt/202511/t20251106_5684051.html',
    coverage: '江苏全省，可选南京',
    access: 'manual',
  },
  {
    name: 'BOSS直聘 · 南京招聘',
    url: 'https://www.zhipin.com/nanjing/',
    description: '打开南京城市站，按职位或公司检索，点进职位查看工作地址。网页可能要求安全验证，沟通或投递按平台提示登录。',
    coverage: '南京城市频道，多行业',
    access: 'manual',
  },
  {
    name: '浙江大学就业服务平台 · 诺唯赞研发技术员',
    url: 'https://www.career.zju.edu.cn/jyxt/sczp/zpztgl/ckZpgwXq.zf?zpxxbh=4C550EEB3E75E06AE0653A68DD0E9B18',
    description: '该职位详情明确写有工作地点南京，并列出南京市栖霞区。可查看专业要求及企业招聘链接，投递前核对企业是否仍在接收简历。',
    coverage: '南京栖霞，生物医药校招单岗',
    access: 'manual',
  },
  {
    name: '南京合信自动化 · 社会招聘',
    url: 'https://www.hecingp.com/job_1/2.html',
    description: '从公司官网进入产品、软件、机械及电气岗位详情。产品经理和后端开发工程师列明工作地点南京，销售工程师和项目经理同时列有其他城市。',
    coverage: '工业自动化企业，逐岗区分南京和多地',
    access: 'collector',
    sourceId: 'nj-market-hecingp-social',
    exampleUrl: 'https://www.hecingp.com/job_details_1/8.html',
  },
  {
    name: '小菜园 · 人才招聘',
    url: 'https://www.xiaocaiyuan.com/cn/contact-us/recruitment/',
    description: '连锁餐饮企业在同页发布各地职位。页内查找“南京”，逐项对照职位名、工作地点及下方的岗位职责。',
    coverage: '餐饮企业多城市招聘，含南京岗位',
    access: 'manual',
  },
];
