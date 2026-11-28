"""Run with: python -m streamlit run app.py"""
import streamlit as st
import plotly.graph_objects as go
from explorer import load_data, filter_routes, export_csv

st.set_page_config(page_title='Airline Route Explorer', page_icon='✈️', layout='wide')
st.caption('COMMERCIAL AVIATION · SFO EDITION')
st.title('✈️ Airline Route Explorer')
st.write('Discover where real airlines fly from San Francisco. Compare destinations and explore the world map.')
st.info('Selected published routes · checked November 28, 2026 · not live schedules or a complete route network.')

@st.cache_data
def get_data():
    return load_data()

airports, routes = get_data()
with st.sidebar:
    st.header('Explore from SFO')
    region = st.radio('Route type', ['All routes', 'US domestic', 'International'])
    airlines = st.multiselect('Airlines', sorted({r['airline'] for r in routes}), help='Leave empty to show all airlines.')
    query = st.text_input('Destination city, country or IATA', placeholder='Try DEL, Mexico or Tokyo')
    unit = st.radio('Distance unit', ['Kilometers', 'Miles'], horizontal=True)
    limit = st.slider('Maximum distance (km)', 500, 21000, 21000, step=500)
    st.caption('Airline names follow published carrier branding. Regional operating carriers may differ.')

found = filter_routes(routes, airlines, region, query, limit)
cols = st.columns(3)
cols[0].metric('Destinations', len({r['destination'] for r in found}))
cols[1].metric('Airlines', len({r['airline'] for r in found}))
cols[2].metric('Airline–route pairs', len(found))
map_tab, data_tab, about_tab = st.tabs(['Route map', 'Route table', 'About & sources'])
with map_tab:
    if not found:
        st.warning('No routes match these filters. Clear the destination search or widen your filters.')
    else:
        fig = go.Figure()
        for code in sorted({r['destination'] for r in found}):
            a, b = airports['SFO'], airports[code]
            carriers = ', '.join(sorted({r['airline'] for r in found if r['destination'] == code}))
            fig.add_trace(go.Scattergeo(
                lon=[float(a['longitude']), float(b['longitude'])],
                lat=[float(a['latitude']), float(b['latitude'])],
                mode='lines', line=dict(width=1.7, color='#38bdf8'),
                hoverinfo='text', text=f'SFO → {code}: {carriers}', showlegend=False))
        codes = ['SFO'] + sorted({r['destination'] for r in found})
        fig.add_trace(go.Scattergeo(
            lon=[float(airports[c]['longitude']) for c in codes],
            lat=[float(airports[c]['latitude']) for c in codes],
            text=codes, mode='markers+text', textposition='top center',
            hovertext=[f"{c} · {airports[c]['city']}" for c in codes], hoverinfo='text',
            marker=dict(size=7, color='#fbbf24'), showlegend=False))
        fig.update_geos(projection_type='natural earth', showland=True,
                        landcolor='#243449', oceancolor='#0e1a2a', showocean=True,
                        showcountries=True, countrycolor='#526078', bgcolor='#0e1a2a')
        fig.update_layout(height=560, margin=dict(l=0,r=0,t=0,b=0), paper_bgcolor='#0e1a2a', font_color='#e2e8f0')
        st.plotly_chart(fig, width='stretch', key='route_map')
        st.caption('Lines illustrate airport connections. Distances are great-circle estimates, not actual flown tracks. The map needs an internet connection to load geographic outlines.')
with data_tab:
    if found:
        factor = 0.621371 if unit == 'Miles' else 1
        label = 'Distance (mi)' if unit == 'Miles' else 'Distance (km)'
        table = [{'From': r['origin'], 'To': r['destination'], 'City': r['city'], 'Country': r['country'], 'Airline': r['airline'], label: round(r['distance_km']*factor), 'Source': r['source_url'], 'Checked': r['checked_on']} for r in found]
        st.dataframe(table, hide_index=True, width='stretch', column_config={'Source': st.column_config.LinkColumn('Source')})
    else:
        st.write('No matching routes.')
    st.download_button('Download filtered routes (CSV · kilometers)', export_csv(found), 'sfo_routes.csv', 'text/csv')
with about_tab:
    st.subheader('A small, expandable aviation project')
    st.write('Version 1 includes selected nonstop routes departing SFO. It does not infer reverse routes, offer connecting itineraries, or include every destination served by each airline. Route availability and seasonal service can change; check airline schedules before travel.')
    st.write('No API key is needed. Airport coordinates are rounded reference values for distance estimates. Every route row records a source and review date.')
    for title, suffix in [('US destinations','united-states'),('Asia','asia'),('Europe and Middle East','europe-and-middle-east'),('Mexico, Canada and Central America','canada-mexico-and-americas')]:
        st.markdown(f'- [{title} — SFO official website](https://www.flysfo.com/nonstop/where-we-fly-{suffix})')
    st.write('To expand: add airports to data/airports.csv and sourced routes to data/routes.csv. The Python logic lives in explorer.py; the interface lives in app.py.')
