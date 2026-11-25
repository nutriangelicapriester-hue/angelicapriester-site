import { site } from '../data/site';

/** Link de WhatsApp com mensagem pronta (identifica a origem do contato). */
export function waLink(message = 'Olá, Angélica! Vim pelo site e quero entender melhor o tratamento da minha pele.') {
  return `https://wa.me/${site.whatsapp}?text=${encodeURIComponent(message)}`;
}
