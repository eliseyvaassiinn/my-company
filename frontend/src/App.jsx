import { useState, useEffect } from 'react'
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom'
import './App.css'

// Шапка сайта
function Header() {
  return (
    <header className="header">
      <Link to="/" className="logo">MyCompany</Link>

      <nav>
        <Link to="/">Главная</Link>
        <Link to="/catalog">Каталог</Link>
        <Link to="/news">Новости</Link>
        <Link to="/management">Управление</Link>
        <Link to="/about">О компании</Link>
        <Link to="/contacts">Контакты</Link>
      </nav>
    </header>
  )
}

// Главная страница
function Home() {
  return (
    <main className="page">
      <h1>Добро пожаловать в MyCompany</h1>
      <p>Современная компания, объединяющая качество и инновации.</p>

      <Link to="/catalog" className="button">
        Перейти в каталог
      </Link>
    </main>
  )
}

// Каталог товаров из Django API
// Каталог товаров с пагинацией
function Catalog() {
  const [products, setProducts] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [currentPage, setCurrentPage] = useState(1)
  const [totalCount, setTotalCount] = useState(0)

  const pageSize = 24
  const totalPages = Math.ceil(totalCount / pageSize)

  useEffect(() => {
    setLoading(true)
    setError('')

    fetch(`http://127.0.0.1:8000/api/products/?page=${currentPage}`)
      .then(response => {
        if (!response.ok) {
          throw new Error('Ошибка сервера')
        }
        return response.json()
      })
      .then(data => {
        setProducts(data.results)
        setTotalCount(data.count)
      })
      .catch(error => {
        console.error(error)
        setError('Не удалось загрузить товары.')
      })
      .finally(() => setLoading(false))
  }, [currentPage])

  if (loading) {
    return (
      <main className="page">
        <h1>Загрузка товаров...</h1>
      </main>
    )
  }

  if (error) {
    return (
      <main className="page">
        <h1>{error}</h1>
      </main>
    )
  }

  return (
    <main className="page">
      <h1>Каталог товаров</h1>

      <p>Всего товаров: {totalCount}</p>

      {products.length === 0 ? (
        <p>Товары пока отсутствуют.</p>
      ) : (
        <>
          <div className="products-grid">
            {products.map(product => (
              <article className="product-card" key={product.id}>
                <h2>{product.name}</h2>

                <p>{product.short_description}</p>

                <p className="price">
                  {product.discount_price
                    ? `${product.discount_price} €`
                    : `${product.price} €`}
                </p>

                <p>В наличии: {product.stock_quantity}</p>

                <p>
                  Статус: {product.is_available ? 'Доступен' : 'Недоступен'}
                </p>
              </article>
            ))}
          </div>

          {totalPages > 1 && (
            <div className="pagination">
              <button
                className="button"
                disabled={currentPage === 1}
                onClick={() => setCurrentPage(currentPage - 1)}
              >
                Назад
              </button>

              {Array.from({ length: totalPages }, (_, index) => (
                <button
                  key={index + 1}
                  className="button"
                  disabled={currentPage === index + 1}
                  onClick={() => setCurrentPage(index + 1)}
                >
                  {index + 1}
                </button>
              ))}

              <button
                className="button"
                disabled={currentPage === totalPages}
                onClick={() => setCurrentPage(currentPage + 1)}
              >
                Далее
              </button>
            </div>
          )}

          <p>
            Страница {currentPage} из {totalPages}
          </p>
        </>
      )}
    </main>
  )
}

// Новости
function News() {
  const news = [
    {
      id: 1,
      icon: '🚀',
      title: 'Расширение компании',
      description: 'Мы продолжаем развиваться и открывать новые возможности для наших клиентов.',
      date: '15 октября 2026'
    },
    {
      id: 2,
      icon: '🌍',
      title: 'Международное присутствие',
      description: 'Мы расширяем международное присутствие и улучшаем обслуживание клиентов.',
      date: '28 сентября 2026'
    },
    {
      id: 3,
      icon: '⭐',
      title: 'Стандарты качества',
      description: 'Мы совершенствуем наши услуги и уделяем больше внимания качеству работы.',
      date: '10 сентября 2026'
    }
  ]

  return (
    <main className="page">
      <h1>Новости MyCompany</h1>
      <p>Последние события, обновления и важная информация о компании.</p>

      <div className="products-grid">
        {news.map(item => (
          <article className="product-card" key={item.id}>
            <div className="product-icon">{item.icon}</div>
            <h2>{item.title}</h2>
            <p>{item.description}</p>
            <span className="product-category">{item.date}</span>
          </article>
        ))}
      </div>
    </main>
  )
}
// Управление
function Management() {
  return (
    <main className="page">
      <h1>Панель управления</h1>

      <p>
        Управление товарами, категориями, производителями,
        клиентами и заказами компании.
      </p>

      <div className="management-card">
        <h2>Администрирование MyCompany</h2>

        <p>
          В панели управления вы можете добавлять, редактировать,
          просматривать и удалять данные компании.
        </p>

        <a
          href="http://127.0.0.1:8000/moderation/"
          className="button"
          target="_blank"
          rel="noreferrer"
        >
          Открыть панель управления
        </a>
      </div>
    </main>
  )
}

// О компании
function About() {
  return (
    <main className="page">
      <h1>О компании</h1>

      <p>
        MyCompany — компания, ориентированная на качество продукции,
        развитие и современные технологии.
      </p>

      <p>
        Наша цель — предоставлять клиентам качественные товары
        и высокий уровень обслуживания.
      </p>
    </main>
  )
}

// Контакты и форма обратной связи
function Contacts() {
  const [form, setForm] = useState({
    name: '',
    email: '',
    subject: '',
    message: ''
  })

  const [errors, setErrors] = useState({})
  const [status, setStatus] = useState('')
  const [sending, setSending] = useState(false)

  function validate() {
    const newErrors = {}

    if (form.name.trim().length < 2) {
      newErrors.name = 'Имя должно содержать минимум 2 символа.'
    }

    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.email)) {
      newErrors.email = 'Введите корректный email.'
    }

    if (form.subject.trim().length < 3) {
      newErrors.subject = 'Тема должна содержать минимум 3 символа.'
    }

    if (form.message.trim().length < 10) {
      newErrors.message = 'Сообщение должно содержать минимум 10 символов.'
    }

    return newErrors
  }

  function handleChange(event) {
    const { name, value } = event.target

    setForm(previous => ({
      ...previous,
      [name]: value
    }))

    setErrors(previous => ({
      ...previous,
      [name]: ''
    }))
  }

  async function handleSubmit(event) {
    event.preventDefault()

    const validationErrors = validate()
    setErrors(validationErrors)
    setStatus('')

    if (Object.keys(validationErrors).length > 0) {
      return
    }

    setSending(true)

    try {
      const response = await fetch(
        'http://127.0.0.1:8000/api/contact/messages/',
        {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json'
          },
          body: JSON.stringify(form)
        }
      )

      const data = await response.json()

      if (!response.ok) {
        setErrors(data)
        throw new Error('Проверьте правильность заполнения формы.')
      }

      setStatus('Ваше сообщение успешно отправлено!')

      setForm({
        name: '',
        email: '',
        subject: '',
        message: ''
      })
    } catch (error) {
      setStatus(error.message || 'Ошибка отправки сообщения.')
    } finally {
      setSending(false)
    }
  }

  return (
    <main className="page">
      <h1>Наши контакты</h1>

      <h2>Наши представительства</h2>

      <div className="countries">
        <Link to="/contacts/france">Франция</Link>
        <Link to="/contacts/ukraine">Украина</Link>
        <Link to="/contacts/austria">Австрия</Link>
      </div>

      <section className="contact-form-section">
        <h2>Свяжитесь с нами</h2>
        <p>Заполните форму, и мы свяжемся с вами.</p>

        <form className="contact-form" onSubmit={handleSubmit} noValidate>
          <label htmlFor="name">Имя</label>
          <input
            id="name"
            name="name"
            value={form.name}
            onChange={handleChange}
            placeholder="Ваше имя"
          />
          {errors.name && <span className="form-error">{errors.name}</span>}

          <label htmlFor="email">Email</label>
          <input
            id="email"
            name="email"
            type="email"
            value={form.email}
            onChange={handleChange}
            placeholder="example@email.com"
          />
          {errors.email && <span className="form-error">{errors.email}</span>}

          <label htmlFor="subject">Тема</label>
          <input
            id="subject"
            name="subject"
            value={form.subject}
            onChange={handleChange}
            placeholder="Тема обращения"
          />
          {errors.subject && <span className="form-error">{errors.subject}</span>}

          <label htmlFor="message">Сообщение</label>
          <textarea
            id="message"
            name="message"
            rows="5"
            value={form.message}
            onChange={handleChange}
            placeholder="Ваше сообщение..."
          />
          {errors.message && <span className="form-error">{errors.message}</span>}

          <button type="submit" className="button" disabled={sending}>
            {sending ? 'Отправка...' : 'Отправить сообщение'}
          </button>

          {status && <p className="form-status">{status}</p>}
        </form>
      </section>
    </main>
  )
}

// Страницы представительств
function Country({ name, city, email, phone }) {
  return (
    <main className="page">
      <h1>{name}</h1>
      <p>Город: {city}</p>
      <p>Email: {email}</p>
      <p>Телефон: {phone}</p>

      <Link to="/contacts">Назад к контактам</Link>
    </main>
  )
}

// Страница 404
function NotFound() {
  return (
    <main className="page">
      <h1>404 — Страница не найдена</h1>
      <Link to="/">Вернуться на главную</Link>
    </main>
  )
}

// Главный компонент
function App() {
  return (
    <BrowserRouter>
      <Header />

      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/catalog" element={<Catalog />} />
        <Route path="/news" element={<News />} />
        <Route path="/management" element={<Management />} />
        <Route path="/about" element={<About />} />
        <Route path="/contacts" element={<Contacts />} />

        <Route
          path="/contacts/france"
          element={
            <Country
              name="Франция"
              city="Париж"
              email="france@mycompany.com"
              phone="+33 1 23 45 67 89"
            />
          }
        />

        <Route
          path="/contacts/ukraine"
          element={
            <Country
              name="Украина"
              city="Киев"
              email="ukraine@mycompany.com"
              phone="+380 44 123 45 67"
            />
          }
        />

        <Route
          path="/contacts/austria"
          element={
            <Country
              name="Австрия"
              city="Вена"
              email="austria@mycompany.com"
              phone="+43 1 234 56 78"
            />
          }
        />

        <Route path="*" element={<NotFound />} />
      </Routes>
    </BrowserRouter>
  )
}

export default App
