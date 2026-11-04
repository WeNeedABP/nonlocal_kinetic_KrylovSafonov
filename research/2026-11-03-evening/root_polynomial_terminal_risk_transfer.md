# Polynomial terminal observations pay changes of the actual future

Date: 2026-11-04. Author: `/root`.
Status: complete auxiliary estimate, awaiting independent audit.
Abbreviation: PTR. This improves the modulus in CTE and includes genuinely
changed, adapted future laws. It supplies no incoming communication theorem
and does not resolve the unrestricted target.

## PTR1. A terminal observation with polynomial translations

Fix dimension d>=1 and stable order `0<sigma<2`. Put `q=1+sigma` and

\[
 p(z)=c_d(1+|z|^2)^{-d},\qquad
 p_\ell(z)=\ell^{-d}p(z/\ell),\quad \int p=1.
                                                        \tag{PTR1}
\]

The exponent is intentional: the density has tail mass of order `K^{-d}`
and translation exponent `2d`. Since `sigma<2<=2d`, the difference
`2d-sigma` is strictly positive. Elementary integration and
`1+|z+a|^2<=2(1+|z|^2)(1+|a|^2)` give

\[
 \int_{|z|>K}p(z)dz\le C_dK^{-d},\qquad K\ge1,
                                                        \tag{PTR2}
\]

\[
 C_d^{-1}(1+|a|)^{-2d}p(z)
 \le p(z-a)\le C_d(1+|a|)^{2d}p(z).
                                                        \tag{PTR3}
\]

All derivatives of p are integrable. For every bounded measurable
`b:R^d->[0,1]`, its convolution `F=p_ell*b` therefore satisfies

\[
 0\le F\le1,\qquad \|D^mF\|_\infty\le C_{d,m}\ell^{-m}.
                                                        \tag{PTR4}
\]

Only this explicitly defined observation is used below. No Student
generator identity or special stochastic representation is assumed.

## PTR2. Gaussian risk controls polynomial-observation risk

For any probability law of `(I,X)`, with `I in {0,1}`, define

\[
 R^G_a=E\operatorname{Var}(I\mid X+aG),\qquad
 R^p_\ell=E\operatorname{Var}(I\mid X+\ell W),
                                                        \tag{PTR5}
\]

where G is standard Gaussian, W has density p, and both observations
are independent of the original pair. For every `K>=1`,

\[
 \boxed{\quad R^p_\ell\le C_dK^dR^G_{K\ell}+C_dK^{-d}.\quad}
                                                        \tag{PTR6}
\]

Indeed, on `|z|<=K ell`, the Gaussian density `g_(K ell)(z)` is at
least `c_d(K ell)^(-d)`, whereas `p_ell(z)<=C_d ell^(-d)`. Thus

\[
 p_\ell(z)1_{|z|\le K\ell}\le C_dK^dg_{K\ell}(z).
                                                        \tag{PTR7}
\]

Let `b_G(y)=P(I=1|X+K ell G=y)`, choosing the Gaussian-density version.
Bayes' squared-error minimization, the bound `(I-b_G)^2<=|I-b_G|`,
PTR7, and PTR2 give

\[
 R^p_\ell
 \le E|I-b_G(X+\ell W)|
 \le 2C_dK^dR^G_{K\ell}+C_dK^{-d}.
\]

The factor two is the exact binary identity
`E|I-P(I=1|observation)|=2 E Var(I|observation)`.
This proof does not reveal a latent observation scale to the decoder.

Apply this at each deterministic time of an OWN actual tagged law
`(I,X_t,V_t)`. Suppose the already established GRB/UCT input is

\[
 \int_0^{T_*}R^G_{e^{-s}}(t)dt\le C_*\omega(s)
       \quad(s\ge s_*,\ \alpha s\le q).
                                                        \tag{PTR8}
\]

Here one may take `omega(s)=s^{-1/2}` on the TSC law's own population,
or `omega(s)=(L(s)/s)^{1/2}` on the original MRP population, where
`L(s)=1+log(2+s)/log(e+log(2+s))`. Let

\[
 \ell=e^{-S},\quad \Omega=\omega(S/2),\quad
 K=\Omega^{-1/(2d)}.
                                                        \tag{PTR9}
\]

For all sufficiently large S, `Omega<1` and `log K<=S/2`, so
`K ell<=e^{-S/2}`. Gaussian Bayes risk is nondecreasing in the noise
width, by adding an independent Gaussian and applying conditional
variance. Consequently PTR6--8, with `alpha S<=q`, imply on every
fixed positive-length interval `J subset (0,T_*)`

\[
 \int_J R^p_\ell(t)dt\le C_{d,C_*,|J|}\Omega^{1/2}.
                                                        \tag{PTR10}
\]

Thus one can choose a single deterministic `tau in J`, depending only
on the original actual law, such that

\[
 r:=R^p_\ell(\tau)\le C\omega(S/2)^{1/2}.
                                                        \tag{PTR11}
\]

The time is chosen before any future replacement or reference row.
The proof controls the actual polynomial posterior risk itself; it
does not substitute a Gaussian posterior into the later definition.

## PTR3. The common terminal test and its exact original fidelity

At this selected time define

\[
 m_i(y)=E[1_{\{I=i\}}p_\ell(y-X_\tau)],\qquad
 b(y)=\frac{m_1(y)}{m_0(y)+m_1(y)},\qquad F=p_\ell*b.
                                                        \tag{PTR12}
\]

The denominator is everywhere positive. The posterior and F are
deterministic and common to both tags. Binary linearity gives the
exact identity

\[
                    E|F(X_\tau)-I|=2r.                 \tag{PTR13}
\]

In particular this uses the ACTUAL receiver. PTR4 gives all smooth
terminal bounds required below. If `a=alpha/q<=1` and `alpha S<=q`,
the interpolation bound between oscillation one and the Lipschitz
bound gives

\[
                       [F]_{C^a_x}\le C^a\ell^{-a}\le C.
                                                        \tag{PTR14}
\]

Thus this terminal test also has the sharp-family kinetic alpha
modulus needed at the inherited BOR/LER interfaces. It is not asserted
to solve the original kinetic equation.

## PTR4. Conditional spatial tails for actual continuations

Set `ell=h_0^{q/sigma}`, where `0<h_0<inf J`. Let rho be ANY original
stopping time with `tau-h_0<=rho<=tau`, and let

\[
                          Y=X_\rho+(\tau-\rho)V_\rho.
                                                        \tag{PTR15}
\]

Assume the original law has an actual even velocity jump compensator
bounded above by `Lambda_0 |w|^{-d-sigma}dw dt`, zero symmetric-
truncation drift, no continuous velocity martingale, and `X'=V`.
Then, conditionally on its actual F_rho,

\[
 P(|X_\tau-Y|>K\ell\mid\mathcal F_\rho)\le C K^{-\sigma}
                  \quad(K\ge1).                        \tag{PTR16}
\]

The same bound holds for any independently or jointly constructed
new continuation from this tagged birth, provided its ACTUAL future
characteristics have these properties with a fixed upper constant
`Lambda_1`. The new row may depend on its own and retained old history,
on I, and on subsequent stopping decisions. A common state-only row,
Markov property, or independence from I is not required. Its existence
and actual admissibility are premises, not conclusions of this lemma.

For completeness, kinetic integration by parts writes the terminal
displacement as `B=integral_rho^tau(tau-u)dV_u`. The image compensator
has integrated tail at radius a at most

\[
 C\Lambda_j\int_\rho^\tau(\tau-u)^\sigma du\ a^{-\sigma}
       \le C\Lambda_jh_0^q a^{-\sigma}.
                                                        \tag{PTR17}
\]

The probability of an image jump larger than a is bounded by this
quantity. The image jumps at most a form a centered square-integrable
martingale whose conditional second moment is at most
`C Lambda_j h_0^q a^(2-sigma)`. Evenness cancels every annular
truncation drift. Conditional Chebyshev and a union bound prove PTR16,
since `ell^sigma=h_0^q`. This argument uses no first moment of the
full stable tail and does not condition the martingale estimate on a
no-large-jump event.

## PTR5. The original future dominates the incoming observation

Choose a structural `K_*>=1` making the right side of PTR16 at most
one half. On `|X_tau-Y|<=K_*ell`, PTR3 gives a pointwise lower bound.
Its conditional probability is at least one half, hence

\[
 E[p_\ell(y-X_\tau)\mid\mathcal F_\rho]
                        \ge c_*p_\ell(y-Y).             \tag{PTR18}
\]

This is a lower comparison of the original ACTUAL observed future.
The good event is averaged out. It is not retained as a new incoming
population or used to change the law's compensator.

Now let `X_tau^new` be a new actual continuation of PTR4, from the
same random tagged birth, and put `B_new=X_tau^new-Y`. The conditional
tail bound and layer integration yield, for every `K>=1`,

\[
 E[(1+|B_{\rm new}|/\ell)^{2d}
                    1_{|B_{\rm new}|\le K\ell}\mid\mathcal F_\rho]
                 \le C K^{2d-\sigma}.                  \tag{PTR19}
\]

Indeed the truncated moment is bounded by a constant plus
`C integral_1^K u^(2d-1)u^(-sigma)du`, and `2d>sigma`.
Using the moment, rather than the maximum translation ratio, is
essential to the exponent obtained below. PTR3, PTR18, and PTR19 give

\[
 E[p_\ell(y-X_\tau^{\rm new})
       1_{|B_{\rm new}|\le K\ell}\mid\mathcal F_\rho]
 \le C K^{2d-\sigma}
             E[p_\ell(y-X_\tau)\mid\mathcal F_\rho].
                                                        \tag{PTR20}
\]

For a new continuation defined by a conditional law, its conditional
expectation on the left is understood on that extension. Both sides
are functions of the same unchanged incoming random history.

## PTR6. Quantitative fidelity under a genuine future change

Multiply PTR20 by `1_{I=i}`, average the SAME birth distribution, and
integrate against the nonnegative deterministic loss `|b(y)-i|`.
The original right-hand expectation is exactly `2r` after summing i.
The omitted new tail has total mass at most `C K^{-sigma}` by PTR16.
By the same binary linearity used in PTR13,

\[
 E|F(X_\tau^{\rm new})-I|
       \le C r K^{2d-\sigma}+C K^{-\sigma},\qquad K\ge1.
                                                        \tag{PTR21}
\]

Choosing `K=r^{-1/(2d)}` for `0<r<=1` proves

\[
 \boxed{\quad E|F(X_\tau^{\rm new})-I|
                          \le C r^{\sigma/(2d)}.\quad}  \tag{PTR22}
\]

If r=0, let K tend to infinity in PTR21. Constants depend only on
dimension, order, and the two upper characteristic bounds. In
particular they do not depend on the choice of stopping birth, the
future feedback's complexity, a finite-factor rank, or the number of
interventions in an honestly admissible new continuation.

This compares a SINGLE smooth terminal test under a changed actual
future. It neither transfers the original rough sharp field nor
asserts equality of the whole future path laws. It does not allow a
new incoming population, an externally biased stopping distribution,
or an uncharged intervention that adds drift or deterministic jumps.

## PTR7. Uniform reference purity and the signed terminal strip

For an arbitrary deterministic additive even row a in a fixed stable
interval, let `u^a(t,x,v)=E_a F(x+(tau-t)v+B^a_(t,tau))`. Its actual
continuation is a special case of PTR4. Since I is known at the birth,
binary linearity also gives

\[
 \sup_{\rho\in[\tau-h_0,\tau]} E|u^a(\rho,X_\rho,V_\rho)-I|
                        \le C r^{\sigma/(2d)},          \tag{PTR23}
\]

where the supremum runs over original stopping times in that strip.
It is not an expectation of a pathwise supremum. The estimate is
uniform over all deterministic references selected AFTER tau and F,
including separate references for the two labels.

For the exact CTE/LER signed excess

\[
 e_\delta^a(t)
   =E[(\phi_I^\delta)'(u^a)L_a u^a-L_k\phi_I^\delta(u^a)],
 \qquad
 \phi_i^\delta(z)
   =-\log\frac{\delta+(1-i)(1-z)+iz}{1+2\delta},
                                                        \tag{PTR24}
\]

the unchanged actual Dynkin identity says that its time integral is
the difference of the endpoint entropy expectations. For `0<delta<=1/2`,
convexity on `[0,1]` gives

\[
 0\le\phi_i^\delta(z)
 \le\delta+|z-i|\log\frac{1+\delta}{\delta}.
                                                        \tag{PTR25}
\]

Both endpoint expectations lie in the same interval starting at zero.
PTR13 and PTR23 therefore yield

\[
 \left|\int_{\tau-h_0}^\tau e_\delta^a(t)dt\right|
 \le\delta+C r^{\sigma/(2d)}\log\frac{1+\delta}{\delta}.
                                                        \tag{PTR26}
\]

This removes only the ABSOLUTE VALUE OF THE SIGNED INTEGRAL. It does
not separately remove the absolute generator drift, the positive
convex entropy production, or their total variations. All actual
heat in the buffered HSE/FBC obligation remains present.

Combining PTR11 with PTR22--26 gives the explicit uniform error

\[
 \varepsilon(h_0)\le C\omega(S/2)^{\sigma/(4d)},\qquad
                  S=\frac{q}{\sigma}\log(1/h_0).
                                                        \tag{PTR27}
\]

Thus on the TSC law's own population one may use
`C S^(-sigma/(8d))`; on the original MRP population one may use
`C (L(S/2)/S)^(sigma/(8d))`, after changing constants. This improves
CTE's previous `C[log S]^(-sigma/2)` terminal-strip modulus. At fixed
h_0 it is still a fixed error, not something that vanishes by taking
alpha to zero alone. Choose the desired entropy error, then delta,
then h_0, then alpha with `alpha S<=q`. No reversed limit order is used.

## Exact dependency and remaining obligation

The Gaussian input is GRB on the original MRP population, or UCT on
the TSC population with its own recomputed source and color budgets.
Those populations must not be interchanged. CTE's already audited
Dynkin identity and terminal test interface supply PTR24; all new
observation, tail, posterior, and replacement comparisons are proved
above. MRA is not needed for PTR22.

The summary index was searched for previous Student/Bayes-risk or
Student/purity transfer statements. Earlier Student observations in
the repository address physical entropy currents and clock responses;
none of the located statements was this conditional terminal Bayes
comparison. This novelty check is not a claim that every older note
has been reread.

PTR does not prove that distinct labels have overlapping incoming
states, pay the earlier buffered signed excess, or supply a uniform
communication constant at a vanishing terminal length. Polynomial
decay in `log(1/h_0)` does not by itself dominate a communication
probability that decays as a power of h_0. The exact target remains
unresolved.
