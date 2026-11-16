# The sharp Besov endpoint for unrestricted stable rows

Date: 2026-11-16 UTC. Author: `/root/target_challenge`.
Identifier: **BEP26**, version 1. Status: written auxiliary theorem;
independent audit requested.

This closes one concrete alternative to the fractional graph-norm
perturbation rejected by RGA and FGD26. Arbitrary rows act on the
velocity Besov space with fine index one. Every larger fine index fails
for the single fixed row in FGD26. The reference resolvent itself does
not gain the fine-index-one space from finite-p data. These are operator
statements, not a proof or refutation of the kinetic Holder target.

## 1. A direct positive estimate

Let `0<sigma<2`, `1<=p<=infinity`, and let

    L_q f(v)=(1/2) integral delta_w^2 f(v) q(v,w)nu_sigma(dw),
    |q(v,w)|<=Lambda,

with the complete stable measure. Positivity is not required for this
estimate. On the circle use an inhomogeneous smooth dyadic decomposition
`P_low + sum_(ell>=0) Delta_ell = I` and define

    ||f||_(B^sigma_(p,r))
       =||P_low f||_p + ||(2^(ell sigma)||Delta_ell f||_p)_ell||_(ell^r).

There is a constant depending on the decomposition and sigma such that

    ||L_q f||_p <= C Lambda ||f||_(B^sigma_(p,1)).             (BEP1)

Here is a direct kernel proof of the needed dyadic estimate. Choose a
smooth compactly supported frequency cutoff equal to one on the support
of the ell-th block. Its inverse Fourier transform is Schwartz. After
rescaling and periodizing, its convolution kernel has L1 norm bounded
uniformly in ell and its second derivative has L1 norm at most
`C 2^(2ell)`. This follows by integrating the absolute values of the
periodized rescaled Schwartz functions over one period; the translates
sum to the full real-line integral. Young's inequality therefore gives

    ||(Delta_ell f)''||_p <= C 2^(2ell)||Delta_ell f||_p.

The integral second-difference formula and the elementary four-term
bound imply

    ||delta_w^2 Delta_ell f||_p
       <=C min(1,2^(2ell)|w|^2)||Delta_ell f||_p.

Integrating the minimum against `|w|^(-1-sigma)dw` gives exactly a
constant times `2^(ell sigma)`. The low block contributes at most
`C||P_low f||_p`. Sum over ell and use Minkowski; this proves BEP1
without an asserted abstract multiplier theorem. It also proves that
the absolute centered-increment integral is finite almost everywhere
for `f in B^sigma_(p,1)` and obeys the same norm bound.

The identical argument works on `R^d`: use a Schwartz kernel on `R^d`
instead of its periodization, and bound the directional second derivative
by `C 2^(2ell)|w|^2`. It also works with an additional Lp norm in physical
time and position, with dyadic blocks in velocity alone, for arbitrary
measurable `q(t,x,v,w)` satisfying the same bound. This positive
Euclidean statement does not require periodic functions to belong to
`L^p(R^d)`.

## 2. One fixed row defeats every larger fine index on the circle

Use FGD26 with its even base chosen to be a power of two, `B=2^m`.
That is allowed by its quantitative lower bound on B. For every fixed
`0<epsilon<1`, FGD26 supplies ONE row `q_epsilon`, continuous off the
zero mark, with `1-epsilon<=q_epsilon<=1+epsilon`, and

    f_N(v)=sum_(j=1)^N j^(-1) B^(-j sigma)cos(B^jv),
    sup_N [||f_N||_infinity+||L0 f_N||_p]<infinity,
    ||L_(q_epsilon)f_N||_p >= c epsilon log(N+1)-C_p         (BEP2)

for every finite p. All integrals use real increments and the full tail.

One can choose the dyadic decomposition above explicitly so that each
displayed frequency belongs to exactly one block. Take an even smooth
chi equal to one for `|xi|<=3/4` and zero for `|xi|>=1`, and put
`psi(xi)=chi(xi/2)-chi(xi)`. Let `P_low` have symbol chi and
`Delta_ell` have symbol `psi(2^(-ell) n)` on integer frequency n.
Then `psi(1)=1` and `psi(2^a)=0` for every nonzero integer a. Thus

    Delta_(mj) f_N = j^(-1) B^(-j sigma)cos(B^jv),

and every other block of f_N vanishes. Normalized circle measure makes
the Lp norm of each cosine equal to the same positive constant c_p.
Consequently, for `1<r<=infinity`,

    sup_N ||f_N||_(B^sigma_(p,r))<infinity,
    ||f_N||_(B^sigma_(p,1))=c_p sum_(j<=N)1/j.              (BEP3)

For every fixed finite p and every r>1, BEP2--3 rule out even a
row-dependent finite bound `B^sigma_(p,r) -> L^p` for this one row.
The row is independent of N, p and r. There is no conflict with BEP1:
the fine-index-one norms in BEP3 grow logarithmically.

## 3. The reference resolvent does not supply this endpoint

Let `g_N=(I-L0)f_N`. Besides its uniformly bounded f_N part, it is a
lacunary cosine sum with coefficients `1/j`. FGD26's conditional
opposite-root estimate gives

    sup_N ||g_N||_p<infinity,  1<=p<infinity.               (BEP4)

The smooth identity `(I-L0)^(-1)g_N=f_N`, together with the exact
fine-index-one norm in BEP3, proves that no finite estimate

    ||(I-L0)^(-1)g||_(B^sigma_(p,1)) <= C ||g||_p           (BEP5)

holds even on the circle. This is already a velocity-only obstruction;
the zero spatial and physical-time modes of a kinetic reference
estimate cannot repair it. It does not rule out additional regularity
of the data or a different nonlinear argument.

## 4. The negative statements can also be localized on the real line

For clarity, the preceding negative proofs used finite-p circle norms.
Here is the extra argument needed for genuine Euclidean norms. Choose
`eta in C_c^infinity(R)` with eta=1 on an open neighborhood of
`I=[-pi,pi]`, and set `F_N=eta f_N`. Keep the same periodic row q on
the full real line. The F_N are smooth compactly supported functions.

First, their Euclidean `B^sigma_(p,r)` norms remain uniformly bounded
for every finite p and r>1. This follows directly from almost-diagonal
kernel bounds, which we spell out. For a dyadic block at scale `2^ell`
and `k>=1`, integration by parts M times in its convolution formula
gives, when `k>=2^ell`,

    ||Delta_ell(eta exp(ikv))||_p <= C_M (2^ell/k)^M.

Every derivative falling on the rescaled Schwartz kernel costs at most
`2^ell`; those falling on eta have fixed finite Lp norms. When
`2^ell>=k`, use the vanishing moments of the dyadic kernel, or integrate
its M-fold antiderivative against the M-th derivative of
`eta exp(ikv)`, to obtain

    ||Delta_ell(eta exp(ikv))||_p <= C_M (k/2^ell)^M.

The low block has the bound `C_M k^(-M)` by the same integration by
parts. Constants may be enlarged to cover the comparable scales.
Choose integer `M>sigma`. For `k=B^j=2^(mj)`, multiplication by the
coefficient `j^(-1)k^(-sigma)` and by `2^(ell sigma)` bounds the
dyadic sequence by the convolution of the sequence supported at mj,
with values `1/j`, against the summable sequence
`C_M 2^(-(M-sigma)|ell-mj|)`. Discrete Young's inequality proves
the claimed uniform Euclidean Besov bounds for every r>1.

Second, on I the difference between `L_q F_N` and `L_q f_N` is
uniformly bounded: eta=1 there, and the nonzero increment error starts
at one fixed positive mark distance from I. Its integral is bounded
by `C Lambda sup_N||f_N||_infinity` using the stable tail. Hence BEP2
on the full circle I gives

    ||L_q F_N||_(L^p(R)) >= c epsilon log(N+1)-C_p.          (BEP6)

This proves the same negative Besov statement in actual Euclidean
finite-p norms, without inserting a periodic nonintegrable function
into `L^p(R)`.

The reference derivatives of F_N are also uniformly bounded in
`L^p(R)`. Use the exact product identity

    L0(eta f_N)=eta L0f_N+f_N L0eta
      +integral [eta(v+w)-eta(v)][f_N(v+w)-f_N(v)]nu_sigma(dw).

The first term is controlled by FGD26 on finitely many periods; the
second by the uniform sup norm and the decaying smooth-cutoff
fractional derivative. For `|w|<=1` and sigma<1, bound the product
by `C|w| sup||f_N||_infinity`, with v restricted to a fixed compact
set. Its stable integral is finite. For `1<=sigma<2`, FGD26's same
conditional-root estimate applied to sine sums gives a uniform local
Lp bound for `f_N'`: its coefficients are
`j^(-1)B^(j(1-sigma))`, with uniformly summable squares. The small-mark
product is then bounded in Lp by `C|w|^2`, which is integrable. For
`|w|>1`, translation invariance of Lp and the uniform bound on f_N
give a bound `C||eta||_p`, integrable against the stable tail. Thus

    sup_N [||F_N||_(L^p(R))+||L0 F_N||_(L^p(R))]<infinity.   (BEP7)

Finally `B^sigma_(p,1)` must diverge for these localized tests, since
BEP1 and BEP6 imply that divergence. Therefore the Euclidean reference
resolvent fails the endpoint estimate too, using
`G_N=(I-L0)F_N` and BEP7. The smooth resolvent identity can be read
directly through Fourier transforms; no domain-extension claim for the
rough operator is used.

## 5. Bindings and exact consequence

FGD26 v1 is
`challenge_one_fixed_row_has_no_fractional_graph_domain.md`,
Git blob `d9d83d42bd8ceabb0627051ae81ba5196a79b11f`.
Its independent audit is
`../audits/root_audit_one_fixed_row_fractional_graph_domain.md`,
Git blob `cb746af4882a0fbbf1413b87c4dcaff745c3fbb7`.
The present argument leaves those frozen bytes unchanged.

The endpoint norm does control every admissible row. What fails is the
matching gain from an Lp reference equation, already before transport.
Thus replacing the failed fractional-Sobolev absorption by the plain
Besov fine-index-one norm does not complete that proposed proof. No
inference about failure of the exact classical Holder target follows.
