/**
 * Bootstrap Icons Mapping for INVIMA Website Content
 * Maps content sections to appropriate Bootstrap Icons
 */

const ICON_MAPPING = {
    // Navigation & UI Elements
    navigation: {
        home: 'house-door',
        back: 'arrow-left',
        menu: 'list',
        search: 'search',
        close: 'x-lg',
        expand: 'chevron-down',
        collapse: 'chevron-up'
    },

    // Main Categories
    categories: {
        alimentos: 'apple',
        medicamentos: 'capsule',
        cosmeticos: 'brush',
        dispositivos: 'stethoscope'
    },

    // Alimentos Section Icons
    alimentos: {
        general: 'apple',
        carne: 'egg-fried',
        'bebidas-alcoholicas': 'cup-straw',
        'pesca-y-acuicultura': 'fish',
        'otros-alimentos-y-bebidas': 'basket',
        'sala-especializada': 'people',
        'plan-nacional-de-ivc': 'clipboard-check',
        'entidades-territoriales': 'geo-alt'
    },

    // Medicamentos Section Icons
    medicamentos: {
        general: 'capsule',
        'medicamentos-de-sintesis-quimica-y-biologicos': 'flask',
        'sala-especializada-medicamentos-sintesis': 'people',
        bioequivalencia: 'bar-chart-line',
        desabastecimientos: 'exclamation-triangle',
        'medicamentos-vitales-no-disponibles': 'heart-pulse',
        'medicamentos-homeopaticos-fitoterapicos-suplementos': 'leaf',
        'sala-especializada-fitoterapicos-homeopaticos-suplementos': 'people',
        'cannabis-medicinal': 'flower1',
        'articulacion-apoyo-tecnico-modelo-ivc-sanitario': 'link-45deg',
        'control-de-publicidad': 'eye',
        'canales-comunicacion-medicamentos': 'chat-dots',
        'normatividad-medicamentos': 'file-earmark-text',
        'preguntas-frecuentes-medicamentos': 'question-circle'
    },

    // Cosméticos Section Icons
    cosmeticos: {
        general: 'brush',
        cosmeticos: 'palette',
        'plaguicidas-domestico-salud-publica': 'bug',
        'higiene-domestica-absorbentes': 'droplet',
        'registro-control-venta-acidos': 'shield-check',
        'preguntas-frecuentes-cosmeticos': 'question-circle'
    },

    // Dispositivos Section Icons
    dispositivos: {
        general: 'stethoscope',
        'dispositivos-medicos-equipos-biomedicos': 'stethoscope',
        'reactivos-diagnostico-in-vitro': 'microscope',
        'componentes-anatomicos': 'heart',
        'sala-especializada-dispositivos-reactivos': 'people',
        'dispositivos-medicos-vitales-no-disponibles': 'exclamation-triangle',
        'base-datos-ddmyot': 'database',
        'estandar-semantico-codificacion-dispositivos': 'tags',
        'investigacion-clinica': 'clipboard-data',
        'preguntas-frecuentes-dispositivos': 'question-circle'
    },

    // Content Types
    content: {
        info: 'info-circle',
        warning: 'exclamation-triangle',
        success: 'check-circle',
        error: 'x-circle',
        document: 'file-earmark-text',
        download: 'download',
        external: 'box-arrow-up-right',
        email: 'envelope',
        phone: 'telephone',
        location: 'geo-alt',
        calendar: 'calendar',
        clock: 'clock',
        user: 'person',
        users: 'people',
        building: 'building',
        link: 'link'
    },

    // Regulatory Content
    regulatory: {
        normatividad: 'file-earmark-text',
        requisitos: 'clipboard-check',
        procedimientos: 'list-check',
        formularios: 'file-earmark-plus',
        certificados: 'award',
        autorizaciones: 'check-circle',
        registros: 'journal-text',
        inspecciones: 'search',
        sanciones: 'exclamation-triangle',
        reportes: 'graph-up'
    },

    // Process Steps
    process: {
        step1: '1-circle',
        step2: '2-circle',
        step3: '3-circle',
        step4: '4-circle',
        step5: '5-circle',
        checklist: 'check-square',
        timeline: 'arrow-right',
        workflow: 'diagram-3'
    },

    // Interactive Elements
    interactive: {
        accordion: 'chevron-down',
        tabs: 'folder',
        modal: 'window',
        tooltip: 'info-circle',
        dropdown: 'chevron-down',
        carousel: 'images',
        gallery: 'grid-3x3-gap'
    },

    // Contact & Communication
    contact: {
        email: 'envelope',
        phone: 'telephone',
        whatsapp: 'whatsapp',
        address: 'geo-alt',
        hours: 'clock',
        contact_form: 'envelope-paper'
    },

    // Statistics & Data
    data: {
        chart: 'bar-chart',
        graph: 'graph-up',
        table: 'table',
        database: 'database',
        analytics: 'pie-chart',
        report: 'file-earmark-bar-graph'
    }
};

/**
 * Get icon path for a given section and type
 * @param {string} category - Main category (alimentos, medicamentos, etc.)
 * @param {string} section - Specific section name
 * @param {string} type - Icon type (default: 'fill')
 * @returns {string} Complete icon path
 */
function getIconPath(category, section, type = 'fill') {
    let iconName = 'circle'; // Default fallback

    // Try to find icon in category-specific mapping
    if (ICON_MAPPING[category] && ICON_MAPPING[category][section]) {
        iconName = ICON_MAPPING[category][section];
    }
    // Try content types
    else if (ICON_MAPPING.content[section]) {
        iconName = ICON_MAPPING.content[section];
    }
    // Try regulatory types
    else if (ICON_MAPPING.regulatory[section]) {
        iconName = ICON_MAPPING.regulatory[section];
    }

    return `/invima_website/static/src/bootstrap-icons/${iconName}.svg`;
}

/**
 * Get icon HTML element
 * @param {string} category - Main category
 * @param {string} section - Specific section
 * @param {Object} options - Additional options (class, size, etc.)
 * @returns {string} HTML img element
 */
function getIconElement(category, section, options = {}) {
    const {
        className = 'content-icon',
        size = '24',
        alt = ''
    } = options;

    const iconPath = getIconPath(category, section);

    return `<img src="${iconPath}"
                 alt="${alt}"
                 class="${className}"
                 width="${size}"
                 height="${size}"
                 loading="lazy">`;
}

// Export for use in templates
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { ICON_MAPPING, getIconPath, getIconElement };
}