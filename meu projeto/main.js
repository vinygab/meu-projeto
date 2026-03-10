/*
  ============================================
  PORTFÓLIO MINIMALISTA - JAVASCRIPT
  ============================================
  
  Este arquivo contém toda a interatividade do portfólio
  Conceitos abordados:
  - Seleção de elementos (DOM)
  - Event listeners
  - Manipulação de classes
  - Scroll suave
  - Validação de formulário
  - LocalStorage
  
  Estrutura:
  1. Seleção de elementos
  2. Menu mobile
  3. Navegação suave
  4. Formulário
  5. Utilitários
*/

/* ============================================
   1. SELEÇÃO DE ELEMENTOS (DOM)
   ============================================ */

/*
  document.getElementById(): Seleciona elemento por ID
  document.querySelector(): Seleciona primeiro elemento que corresponde ao seletor
  document.querySelectorAll(): Seleciona todos os elementos que correspondem
*/

const hamburger = document.getElementById('hamburger');
const navMenu = document.getElementById('navMenu');
const navLinks = document.querySelectorAll('.nav-link');
const contactForm = document.getElementById('contactForm');

/* ============================================
   2. MENU MOBILE
   ============================================ */

/*
  Toggle do menu mobile:
  - Adiciona/remove classe 'active' ao hamburger e menu
  - Quando ativo, o menu fica visível (CSS controla)
  - Quando inativo, o menu fica escondido
*/

if (hamburger) {
    hamburger.addEventListener('click', function() {
        // classList.toggle(): adiciona a classe se não existir, remove se existir
        hamburger.classList.toggle('active');
        navMenu.classList.toggle('active');
    });
}

/*
  Fechar menu ao clicar em um link
  - Percorre todos os links de navegação
  - Adiciona event listener a cada um
  - Ao clicar, remove a classe 'active' do menu
*/

navLinks.forEach(link => {
    link.addEventListener('click', function() {
        hamburger.classList.remove('active');
        navMenu.classList.remove('active');
    });
});

/* ============================================
   3. NAVEGAÇÃO SUAVE (SMOOTH SCROLL)
   ============================================ */

/*
  Scroll suave ao clicar em links de navegação
  - Seleciona o elemento alvo (href="#about" → #about)
  - Calcula a posição do elemento
  - Anima o scroll até lá
*/

navLinks.forEach(link => {
    link.addEventListener('click', function(event) {
        // Pega o href do link (ex: "#about")
        const targetId = this.getAttribute('href');
        
        // Se o href começa com #, é um link de âncora
        if (targetId.startsWith('#')) {
            event.preventDefault(); // Evita o comportamento padrão
            
            // Seleciona o elemento alvo
            const targetElement = document.querySelector(targetId);
            
            if (targetElement) {
                // scrollIntoView com behavior 'smooth' faz a animação
                targetElement.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        }
    });
});

/*
  Botão "Vamos Conversar" também usa scroll suave
  - Mesmo comportamento dos links de navegação
*/

const ctaButton = document.querySelector('.hero .btn--primary');
if (ctaButton) {
    ctaButton.addEventListener('click', function(event) {
        event.preventDefault();
        const contactSection = document.querySelector('#contact');
        if (contactSection) {
            contactSection.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
}

/* ============================================
   4. FORMULÁRIO DE CONTATO
   ============================================ */

/*
  Validação e envio do formulário
  - Valida os campos
  - Mostra mensagens de erro/sucesso
  - Limpa o formulário após envio
  - Salva dados no localStorage (opcional)
*/

if (contactForm) {
    contactForm.addEventListener('submit', function(event) {
        // Evita o envio padrão do formulário
        event.preventDefault();
        
        // Seleciona os campos do formulário
        const nameInput = document.getElementById('name');
        const emailInput = document.getElementById('email');
        const messageInput = document.getElementById('message');
        
        // Pega os valores
        const name = nameInput.value.trim();
        const email = emailInput.value.trim();
        const message = messageInput.value.trim();
        
        // Valida se os campos estão preenchidos
        if (!name || !email || !message) {
            alert('Por favor, preencha todos os campos!');
            return;
        }
        
        // Valida o formato do email
        if (!isValidEmail(email)) {
            alert('Por favor, insira um email válido!');
            return;
        }
        
        // Se passou na validação, simula envio
        console.log('Formulário enviado:', { name, email, message });
        
        // Salva no localStorage (dados persistem no navegador)
        saveContactMessage({ name, email, message });
        
        // Mostra mensagem de sucesso
        alert('Mensagem enviada com sucesso! Obrigado por entrar em contato.');
        
        // Limpa o formulário
        contactForm.reset();
    });
}

/* ============================================
   5. UTILITÁRIOS
   ============================================ */

/*
  Valida se um email tem formato correto
  - Usa expressão regular (regex)
  - Retorna true se válido, false se inválido
*/

function isValidEmail(email) {
    // Expressão regular simples para validar email
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

/*
  Salva mensagem de contato no localStorage
  - localStorage: armazena dados no navegador (persistem após fechar)
  - JSON.stringify(): converte objeto em string
  - JSON.parse(): converte string em objeto
*/

function saveContactMessage(message) {
    // Pega as mensagens já salvas (ou array vazio se não houver)
    let messages = JSON.parse(localStorage.getItem('contactMessages')) || [];
    
    // Adiciona a nova mensagem com timestamp
    messages.push({
        ...message,
        timestamp: new Date().toLocaleString('pt-BR')
    });
    
    // Salva de volta no localStorage
    localStorage.setItem('contactMessages', JSON.stringify(messages));
    
    console.log('Mensagem salva no localStorage');
}

/*
  Recupera mensagens salvas do localStorage
  - Útil para debug ou para mostrar histórico
*/

function getContactMessages() {
    return JSON.parse(localStorage.getItem('contactMessages')) || [];
}

/* ============================================
   6. EFEITOS ADICIONAIS (OPCIONAL)
   ============================================ */

/*
  Animação ao fazer scroll
  - Detecta quando um elemento entra na viewport
  - Adiciona classe para ativar animação CSS
*/

const observerOptions = {
    threshold: 0.1, // Elemento precisa estar 10% visível
    rootMargin: '0px 0px -100px 0px' // Inicia animação 100px antes de entrar
};

const observer = new IntersectionObserver(function(entries) {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            // Adiciona classe quando elemento entra na viewport
            entry.target.classList.add('in-view');
            // Opcional: para de observar após animar
            // observer.unobserve(entry.target);
        }
    });
}, observerOptions);

// Observa todos os project-cards
document.querySelectorAll('.project-card').forEach(card => {
    observer.observe(card);
});

/* ============================================
   DICAS DE APRENDIZADO - JAVASCRIPT
   ============================================ */

/*
  SELEÇÃO DE ELEMENTOS:
  - document.getElementById('id'): Seleciona por ID (único)
  - document.querySelector('.classe'): Seleciona primeiro com seletor CSS
  - document.querySelectorAll('.classe'): Seleciona todos com seletor CSS
  
  EVENT LISTENERS:
  - addEventListener('click', função): Executa função ao clicar
  - addEventListener('submit', função): Executa ao enviar formulário
  - event.preventDefault(): Evita comportamento padrão
  
  MANIPULAÇÃO DE CLASSES:
  - classList.add('classe'): Adiciona classe
  - classList.remove('classe'): Remove classe
  - classList.toggle('classe'): Alterna (adiciona se não tiver, remove se tiver)
  - classList.contains('classe'): Verifica se tem classe
  
  STRINGS:
  - trim(): Remove espaços em branco
  - toUpperCase(): Converte para maiúscula
  - toLowerCase(): Converte para minúscula
  - includes(): Verifica se contém texto
  
  ARRAYS:
  - forEach(): Percorre cada item
  - map(): Transforma cada item
  - filter(): Filtra itens
  - find(): Encontra primeiro item
  
  OBJETOS E JSON:
  - JSON.stringify(): Converte objeto em string
  - JSON.parse(): Converte string em objeto
  - Object.keys(): Pega as chaves
  - Object.values(): Pega os valores
  
  LOCALSTORAGE:
  - localStorage.setItem('chave', valor): Salva
  - localStorage.getItem('chave'): Recupera
  - localStorage.removeItem('chave'): Remove
  - localStorage.clear(): Limpa tudo
  
  VALIDAÇÃO:
  - Sempre validar dados do usuário
  - Usar regex para padrões complexos
  - Mostrar mensagens de erro claras
  
  DEBUGGING:
  - console.log(): Mostra mensagens no console
  - console.error(): Mostra erros
  - console.table(): Mostra dados em tabela
  - F12 ou Ctrl+Shift+I: Abre DevTools do navegador
*/

// Exemplo de debug:
console.log('Portfólio carregado com sucesso!');
console.log('Mensagens salvas:', getContactMessages());
