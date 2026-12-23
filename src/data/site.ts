// Dados centrais do negócio — altere aqui e o site inteiro atualiza.
export const site = {
  name: 'Angélica Priester',
  role: 'Nutricionista e Esteticista',
  url: 'https://angelicapriester.com.br',
  crn: 'CRN-8 16894',
  years: 9,
  whatsapp: '5546991205575',
  whatsappDisplay: '(46) 99120-5575',
  instagram: 'https://www.instagram.com/nutriesteticista.ange/',
  instagramHandle: '@nutriesteticista.ange',
  city: 'Francisco Beltrão',
  state: 'PR',
};

// Feedbacks reais e autorizados. Enquanto a lista estiver vazia, a seção não aparece no site publicado.
// Exemplo: { texto: 'texto do feedback', nome: 'M. S.' }
export const feedbacks: { texto: string; nome: string }[] = [];

export const programs = {
  dsm: { code: 'DSM', name: 'Domine seu Melasma', href: '/tratamento-melasma' },
  dsa: { code: 'DSA', name: 'Domine sua Acne', href: '/tratamento-acne' },
};
