# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request
import os
import re
import requests

class InvimaWebsiteController(http.Controller):

    @http.route('/productos-vigilados', type='http', auth='public', website=True)
    def productos_vigilados(self, **kw):
        return request.render('invima_website.productos_vigilados')

    @http.route('/productos-vigilados/alimentos', type='http', auth='public', website=True)
    def alimentos_y_bebidas(self, **kw):
        return request.render('invima_website.alimentos_y_bebidas')

    @http.route('/productos-vigilados/alimentos/carne', type='http', auth='public', website=True)
    def carne_subpage(self, **kw):
        return request.render('invima_website.alimentos_carne')

    @http.route('/productos-vigilados/alimentos/bebidas-alcoholicas', type='http', auth='public', website=True)
    def bebidas_alcoholicas_subpage(self, **kw):
        return request.render('invima_website.alimentos_bebidas_alcoholicas')

    @http.route('/productos-vigilados/alimentos/pesca-y-acuicultura', type='http', auth='public', website=True)
    def pesca_acuicultura_subpage(self, **kw):
        return request.render('invima_website.alimentos_pesca_y_acuicultura')

    @http.route('/productos-vigilados/alimentos/otros-alimentos-y-bebidas', type='http', auth='public', website=True)
    def otros_alimentos_subpage(self, **kw):
        return request.render('invima_website.alimentos_otros_alimentos_y_bebidas')

    @http.route('/productos-vigilados/alimentos/sala-especializada', type='http', auth='public', website=True)
    def sala_especializada_subpage(self, **kw):
        return request.render('invima_website.alimentos_sala_especializada')

    @http.route('/productos-vigilados/alimentos/plan-nacional-de-ivc', type='http', auth='public', website=True)
    def plan_nacional_ivc_subpage(self, **kw):
        return request.render('invima_website.alimentos_plan_nacional_de_ivc')

    @http.route('/productos-vigilados/alimentos/entidades-territoriales', type='http', auth='public', website=True)
    def entidades_territoriales_subpage(self, **kw):
        return request.render('invima_website.alimentos_entidades_territoriales')

    @http.route('/productos-vigilados/medicamentos-y-productos-biologicos', type='http', auth='public', website=True)
    def medicamentos_productos_biologicos(self, **kw):
        return request.render('invima_website.medicamentos_productos_biologicos')

    @http.route('/productos-vigilados/medicamentos-y-productos-biologicos/medicamentos-de-sintesis-quimica-y-biologicos', type='http', auth='public', website=True)
    def medicamentos_medicamentos_de_sintesis_quimica_y_biologicos(self, **kw):
        return request.render('invima_website.medicamentos_medicamentos_de_sintesis_quimica_y_biologicos')

    @http.route('/productos-vigilados/medicamentos-y-productos-biologicos/sala-especializada-medicamentos-sintesis', type='http', auth='public', website=True)
    def medicamentos_sala_especializada_medicamentos_sintesis(self, **kw):
        return request.render('invima_website.medicamentos_sala_especializada_medicamentos_sintesis')

    @http.route('/productos-vigilados/medicamentos-y-productos-biologicos/medicamentos-vitales-no-disponibles', type='http', auth='public', website=True)
    def medicamentos_medicamentos_vitales_no_disponibles(self, **kw):
        return request.render('invima_website.medicamentos_medicamentos_vitales_no_disponibles')

    @http.route('/productos-vigilados/medicamentos-y-productos-biologicos/medicamentos-homeopaticos-fitoterapicos-suplementos', type='http', auth='public', website=True)
    def medicamentos_medicamentos_homeopaticos_fitoterapicos_suplementos(self, **kw):
        return request.render('invima_website.medicamentos_medicamentos_homeopaticos_fitoterapicos_suplementos')

    @http.route('/productos-vigilados/medicamentos-y-productos-biologicos/sala-especializada-fitoterapicos-homeopaticos-suplementos', type='http', auth='public', website=True)
    def medicamentos_sala_especializada_fitoterapicos_homeopaticos_suplementos(self, **kw):
        return request.render('invima_website.medicamentos_sala_especializada_fitoterapicos_homeopaticos_suplementos')

    @http.route('/productos-vigilados/medicamentos-y-productos-biologicos/articulacion-apoyo-tecnico-modelo-ivc-sanitario', type='http', auth='public', website=True)
    def medicamentos_articulacion_apoyo_tecnico_modelo_ivc_sanitario(self, **kw):
        return request.render('invima_website.medicamentos_articulacion_apoyo_tecnico_modelo_ivc_sanitario')

    @http.route('/productos-vigilados/medicamentos-y-productos-biologicos/control-de-publicidad', type='http', auth='public', website=True)
    def medicamentos_control_de_publicidad(self, **kw):
        return request.render('invima_website.medicamentos_control_de_publicidad')

    @http.route('/productos-vigilados/medicamentos-y-productos-biologicos/canales-comunicacion-medicamentos', type='http', auth='public', website=True)
    def medicamentos_canales_comunicacion_medicamentos(self, **kw):
        return request.render('invima_website.medicamentos_canales_comunicacion_medicamentos')

    @http.route('/productos-vigilados/medicamentos-y-productos-biologicos/normatividad-medicamentos', type='http', auth='public', website=True)
    def medicamentos_normatividad_medicamentos(self, **kw):
        return request.render('invima_website.medicamentos_normatividad_medicamentos')

    @http.route('/productos-vigilados/medicamentos-y-productos-biologicos/bioequivalencia', type='http', auth='public', website=True)
    def medicamentos_bioequivalencia(self, **kw):
        return request.render('invima_website.medicamentos_bioequivalencia')

    @http.route('/productos-vigilados/medicamentos-y-productos-biologicos/desabastecimientos', type='http', auth='public', website=True)
    def medicamentos_desabastecimientos(self, **kw):
        return request.render('invima_website.medicamentos_desabastecimientos')

    @http.route('/productos-vigilados/medicamentos-y-productos-biologicos/cannabis-medicinal', type='http', auth='public', website=True)
    def medicamentos_cannabis_medicinal(self, **kw):
        return request.render('invima_website.medicamentos_cannabis_medicinal')

    @http.route('/productos-vigilados/medicamentos-y-productos-biologicos/preguntas-frecuentes-medicamentos', type='http', auth='public', website=True)
    def medicamentos_preguntas_frecuentes_medicamentos(self, **kw):
        return request.render('invima_website.medicamentos_preguntas_frecuentes_medicamentos')

    @http.route('/cosmeticos-aseo-plaguicidas', type='http', auth='public', website=True)
    def cosmeticos_aseo_plaguicidas(self, **kw):
        return request.render('invima_website.cosmeticos_aseo_plaguicidas')

    @http.route('/cosmeticos-aseo-plaguicidas/cosmeticos', type='http', auth='public', website=True)
    def cosmeticos_cosmeticos(self, **kw):
        return request.render('invima_website.cosmeticos_cosmeticos')

    @http.route('/cosmeticos-aseo-plaguicidas/plaguicidas', type='http', auth='public', website=True)
    def cosmeticos_plaguicidas_domestico(self, **kw):
        return request.render('invima_website.cosmeticos_plaguicidas_domestico')

    @http.route('/cosmeticos-aseo-plaguicidas/higiene', type='http', auth='public', website=True)
    def cosmeticos_higiene_domestica(self, **kw):
        return request.render('invima_website.cosmeticos_higiene_domestica')

    @http.route('/cosmeticos-aseo-plaguicidas/registro-acidos', type='http', auth='public', website=True)
    def cosmeticos_registro_acidos(self, **kw):
        return request.render('invima_website.cosmeticos_registro_acidos')

    @http.route('/cosmeticos-aseo-plaguicidas/preguntas-frecuentes', type='http', auth='public', website=True)
    def cosmeticos_preguntas_frecuentes(self, **kw):
        return request.render('invima_website.cosmeticos_preguntas_frecuentes')


    @http.route('/productos-vigilados/dispositivos-medicos', type='http', auth='public', website=True)
    def dispositivos_medicos(self, **kw):
        return request.render('invima_website.dispositivos_medicos')

    @http.route('/productos-vigilados/dispositivos-medicos/dispositivos-medicos-equipos-biomedicos', type='http', auth='public', website=True)
    def dispositivos_dispositivos_medicos_equipos_biomedicos(self, **kw):
        return request.render('invima_website.dispositivos_dispositivos_medicos_equipos_biomedicos')

    @http.route('/productos-vigilados/dispositivos-medicos/reactivos-diagnostico-in-vitro', type='http', auth='public', website=True)
    def dispositivos_reactivos_diagnostico_in_vitro(self, **kw):
        return request.render('invima_website.dispositivos_reactivos_diagnostico_in_vitro')

    @http.route('/productos-vigilados/dispositivos-medicos/componentes-anatomicos', type='http', auth='public', website=True)
    def dispositivos_componentes_anatomicos(self, **kw):
        return request.render('invima_website.dispositivos_componentes_anatomicos')

    @http.route('/productos-vigilados/dispositivos-medicos/sala-especializada-dispositivos-reactivos', type='http', auth='public', website=True)
    def dispositivos_sala_especializada_dispositivos_reactivos(self, **kw):
        return request.render('invima_website.dispositivos_sala_especializada_dispositivos_reactivos')

    @http.route('/productos-vigilados/dispositivos-medicos/dispositivos-medicos-vitales-no-disponibles', type='http', auth='public', website=True)
    def dispositivos_dispositivos_medicos_vitales_no_disponibles(self, **kw):
        return request.render('invima_website.dispositivos_dispositivos_medicos_vitales_no_disponibles')

    @http.route('/productos-vigilados/dispositivos-medicos/base-datos-ddmyot', type='http', auth='public', website=True)
    def dispositivos_base_datos_ddmyot(self, **kw):
        return request.render('invima_website.dispositivos_base_datos_ddmyot')

    @http.route('/productos-vigilados/dispositivos-medicos/estandar-semantico-codificacion-dispositivos', type='http', auth='public', website=True)
    def dispositivos_estandar_semantico_codificacion_dispositivos(self, **kw):
        return request.render('invima_website.dispositivos_estandar_semantico_codificacion_dispositivos')

    @http.route('/productos-vigilados/dispositivos-medicos/investigacion-clinica', type='http', auth='public', website=True)
    def dispositivos_investigacion_clinica(self, **kw):
        return request.render('invima_website.dispositivos_investigacion_clinica')

    @http.route('/productos-vigilados/dispositivos-medicos/preguntas-frecuentes-dispositivos', type='http', auth='public', website=True)
    def dispositivos_preguntas_frecuentes_dispositivos(self, **kw):
        return request.render('invima_website.dispositivos_preguntas_frecuentes_dispositivos')

    @http.route('/node/<int:node_id>', type='http', auth='public', website=True)
    def node_page(self, node_id, **kw):
        # Map node IDs to subpages
        node_mapping = {
            36: ('alimentos', 'carne'),
            38: ('alimentos', 'pesca-y-acuicultura'),
            39: ('alimentos', 'otros-alimentos-y-bebidas'),
            41: ('alimentos', 'sala-especializada'),
            42: ('alimentos', 'plan-nacional-de-ivc'),
            44: ('alimentos', 'entidades-territoriales'),
            64: ('medicamentos', 'medicamentos-de-sintesis-quimica-y-biologicos'),
            114: ('medicamentos', 'bioequivalencia'),
            116: ('medicamentos', 'desabastecimientos'),
            95: ('medicamentos', 'cannabis-medicinal'),
            125: ('medicamentos', 'control-de-publicidad'),
            69: ('dispositivos', 'dispositivos-medicos-equipos-biomedicos'),
            71: ('dispositivos', 'reactivos-diagnostico-in-vitro'),
            72: ('dispositivos', 'componentes-anatomicos'),
            73: ('dispositivos', 'sala-especializada-dispositivos-reactivos'),
            74: ('dispositivos', 'dispositivos-medicos-vitales-no-disponibles'),
            184: ('dispositivos', 'preguntas-frecuentes-dispositivos'),
        }
        
        if node_id in node_mapping:
            category, subpage = node_mapping[node_id]
            if category == 'alimentos':
                template_subpage = subpage.replace('-', '_')
                return request.render(f'invima_website.alimentos_{template_subpage}')
            elif category == 'medicamentos':
                template_subpage = subpage.replace('-', '_')
                return request.render(f'invima_website.medicamentos_{template_subpage}')
            elif category == 'dispositivos':
                template_subpage = subpage.replace('-', '_')
                return request.render(f'invima_website.dispositivos_{template_subpage}')

    @http.route('/invima_website/prefetch_docs', type='http', auth='public', website=True)
    def prefetch_docs(self, src=None, template_id='default', **kw):
        if not src:
            return request.not_found()
        try:
            resp = requests.get(src, timeout=60)
            resp.raise_for_status()
        except Exception:
            return request.not_found()
        html = resp.text
        pattern = r'href=["\']([^"\']+\.(?:pdf|docx?|xlsx?|xls))(?:["\'])'
        links = re.findall(pattern, html, flags=re.IGNORECASE)
        if not links:
            return request.make_response('[]', [('Content-Type', 'application/json')])
        attachments_dir = r"D:\INVIMA\Odoo17_Dev\odoo-custom-addons\invima_website\static\attachments"
        sub = os.path.join(attachments_dir, template_id)
        os.makedirs(sub, exist_ok=True)
        seen = set()
        results = []
        for href in links:
            url = href
            if href.startswith('/'):
                url = 'https://www.invima.gov.co' + href
            if url in seen:
                continue
            seen.add(url)
            filename = url.split('/')[-1].split('?')[0]
            safe_name = re.sub(r"[^A-Za-z0-9._-]", "_", filename)
            dst = os.path.join(sub, safe_name)
            ok = False
            if not os.path.exists(dst):
                try:
                    r = requests.get(url, timeout=60)
                    r.raise_for_status()
                    with open(dst, 'wb') as f:
                        f.write(r.content)
                    ok = True
                except Exception:
                    ok = False
            else:
                ok = True
            results.append({
                'url': url,
                'filename': safe_name,
                'stored': ok,
                'path': f'/invima_website/static/attachments/{template_id}/{safe_name}'
            })
        import json
        body = json.dumps(results)
        return request.make_response(body, [('Content-Type', 'application/json')])
        return request.not_found()

    @http.route('/invima_website/cache_doc', type='http', auth='public', website=True)
    def cache_doc(self, src=None, template_id='medicamentos_sala_especializada_medicamentos_sintesis', **kw):
        if not src:
            return request.not_found()
        if not re.match(r'^https?://(www\.)?invima\.gov\.co/.*', src):
            return request.not_found()
        if not re.search(r'\.(pdf|doc|docx|xls|xlsx)(\?|$)', src, re.IGNORECASE):
            return request.not_found()

        attachments_dir = r"D:\INVIMA\Odoo17_Dev\odoo-custom-addons\invima_website\static\attachments"
        sub = os.path.join(attachments_dir, template_id)
        os.makedirs(sub, exist_ok=True)

        filename = src.split('/')[-1].split('?')[0]
        safe_name = re.sub(r"[^A-Za-z0-9._-]", "_", filename)
        dst = os.path.join(sub, safe_name)

        if not os.path.exists(dst):
            try:
                resp = requests.get(src, timeout=60)
                resp.raise_for_status()
                with open(dst, 'wb') as f:
                    f.write(resp.content)
            except Exception:
                return request.not_found()

        content_type = 'application/pdf'
        if safe_name.lower().endswith('.doc'):
            content_type = 'application/msword'
        elif safe_name.lower().endswith('.docx'):
            content_type = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
        elif safe_name.lower().endswith('.xls'):
            content_type = 'application/vnd.ms-excel'
        elif safe_name.lower().endswith('.xlsx'):
            content_type = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'

        with open(dst, 'rb') as f:
            data = f.read()
        headers = [
            ('Content-Type', content_type),
            ('Content-Disposition', f'inline; filename="{safe_name}"'),
            ('Accept-Ranges', 'bytes')
        ]
        return request.make_response(data, headers=headers)