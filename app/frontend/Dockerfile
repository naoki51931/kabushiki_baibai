FROM node:22-alpine

WORKDIR /srv
COPY app/frontend/package.json /srv/package.json
RUN npm install
COPY app/frontend /srv
CMD ["npm", "run", "dev"]
