# A deterministic partial spatial chart for actual separated source currents

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: auxiliary theorem. It realizes SSC in an injective deterministic
chart with a Lipschitz physical inverse and proves the corresponding
absolutely-continuous-part complementarity. It does not supply a
receiving density or a strong divergence-locality theorem.

## PSC1. A compact velocity population and its continuity balance

Use the scalar actual bounded-jump law and compact nonnegative C2
entropy eta in SEB/SSC. Put

  U(t,x)=E[eta(V_t)1_(X_t<=x)],
  G(t,x)=E[(L_t eta)(V_t)1_(X_t<=x)],
  mu_eta(t,dx)=E[eta(V_t)delta_(X_t)(dx)],
  j_eta(t,dx)=E[V_t eta(V_t)delta_(X_t)(dx)].

Let M=sup{|v|:v in supp eta} and C=sup|G|<infinity. The exact
cumulative balance, as a distribution in physical (t,x), is

             partial_t U=G-j_eta,
             partial_x U=mu_eta.                    (PSC1)

The actual drift L eta, with its original row, is included in G.
Moreover -M mu_eta<=j_eta<=M mu_eta. The every-time nonatomic spatial
law and the bounded test/moment assumptions give a continuous U;
its spatial modulus is uniform on a compact buffered time interval.

Consequently, for s<t and every x,

 U(s,x-M(t-s))-C(t-s) <= U(t,x)
                      <= U(s,x+M(t-s))+C(t-s).       (PSC2)

For example partial_t U+M partial_x U>=-C and
partial_t U-M partial_x U<=C. Integrate these constant-characteristic
distribution inequalities, then use the continuous representative.
No differentiability of the kernel or of the physical density is used.

## PSC2. The inverse chart is jointly Lipschitz

For each t define the strictly increasing continuous bijection

      S_t(x)=x+U(t,x),    Q(t,y)=S_t^(-1)(y).        (PSC3)

It is onto the line because U is bounded. Monotonicity of U gives
0<=Q(t,y2)-Q(t,y1)<=y2-y1 for y2>y1. Applying PSC2 at
Q(s,y) plus or minus (M+C)(t-s) gives

 |Q(t,y)-Q(s,z)| <= |y-z|+(M+C)|t-s|.              (PSC4)

Thus G_part(t,y)=(t,Q(t,y)) is an injective Lipschitz physical map.
The forward map is continuous, but no Lipschitz bound for it is
asserted. Write q=partial_y Q, so 0<=q<=1 almost everywhere.

At each time the elementary interval change of variables gives

   (S_t)_# dx=q(t,y)dy,
   (S_t)_# mu_eta(t,dx)=(1-q(t,y))dy.               (PSC5)

Indeed U(t,Q(t,y))=y-Q(t,y); its increment across an interval is
exactly the mu_eta mass of the corresponding physical interval.
These identities include singular physical eta populations.

## PSC3. The inverse time derivative retains the actual source

Push j_eta through S_t. It is absolutely continuous with respect to
the second measure in PSC5. Thus it has a density

       (1-q) u_eta,    |u_eta|<=M,                 (PSC6)

where u_eta is the actual eta-weighted conditional velocity, expressed
in this chart wherever 1-q>0. Its value where 1-q=0 is immaterial.
Then the exact inverse relation is

       Q_t=(1-q)u_eta-q G(t,Q(t,y))                 (PSC7)

almost everywhere.

One justified passage to PSC7 is to convolve PSC1 in physical x.
For positive observation width, the inverse has the classical
implicit derivative (j_eta,e-G_e)/(1+mu_eta,e). All inverse maps have
the uniform bound PSC4 and converge locally uniformly. Their y and
t derivatives therefore converge distributionally to q and Q_t.
The pushed flux measures converge because S_e converges locally
uniformly and the original finite flux is convolved in x. Finally
G_e converges uniformly in x, essentially uniformly in t, by the
uniform spatial nonatomicity modulus and bounded L eta. Its pullback
through the uniformly converging inverses has the same convergence.
Thus the product with the bounded q_e passes, proving PSC7.

In particular, q=0 implies Q_t=u_eta, while q=1 implies
Q_t=-G(t,Q). The source correction must not be discarded on either
side of this relation.

## PSC4. The actual separated cohort has a finite normal lift here

Use SSC's retained upper-source cohorts, with post-source velocities
in a bounded band separated above supp eta, and stop on leaving that
band or its buffer. Define

      y_t=X_t+U(t,X_t)=X_t+Y_t.

SEB/SSC give the actual continuous BV identity

      dy_t=(V_t+G(t,X_t))dt+dN_tau(t).             (PSC8)

After summing actual births and their original stopped continuations,
let mu be the time occupation in (t,y), let vbar mu be its actual
velocity flux, and let n be the nonnegative pushed dN measure. Then

      J_part=(mu,(vbar+G(t,Q))mu+n),
      div J_part=B_birth-B_exit.                   (PSC9)

All these measures are finite on the retained strip, by SSC's source
count and separated weighted-clock bounds. This is a normal current
with its true finite birth and exit boundary. Adding a sufficiently
large multiple of t to y puts both components in a fixed positive
cone; that affine shear changes no normality statement.

Unlike the unproved full tagged Minty lift, PSC9 is constructed from
actual continuous-BV path lifts. The physical map G_part is Lipschitz
and takes each such lifted path back to (t,X_t). Its normal-current
pushforward is therefore exactly the actual cohort physical transport
current (time occupation, actual velocity flux).

## PSC5. Bounded-density births and complementary ordinary components

Now assume the whole ordinary graph and retain incoming sources with
eta(u_0)>=eta_*>0. The actual pre-source category has rate at most
Gamma. As physical measures its birth distribution is bounded by
(Gamma/eta_*) mu_eta(t,dx)dt. Applying PSC5 proves the sharper chart
source bound

        B_birth <=(Gamma/eta_*)(1-q)dt dy.          (PSC10)

The receiving cohort stays outside supp eta. By the whole graph its
ordinary time occupation is mutually singular with mu_eta(t,dx)dt.
The same injective chart change preserves that singularity. Thus

        mu is singular relative to (1-q)dt dy.

In particular its absolutely continuous part m(t,y)dt dy satisfies

             m=0 almost everywhere on {q<1}.       (PSC11)

The absolutely continuous part of the separated count n has the
opposite support:

             n_ac=0 almost everywhere on {q>0}.    (PSC12)

Here is a careful chain-rule proof of PSC12. Parametrize each actual
continuous-BV lifted curve by arclength. At every point where Q is
Frechet differentiable, its derivative along that curve is the
ordinary directional derivative. The exceptional ambient set for Q
is Lebesgue null. The singular parts of the positive path measures
mu and n can also be placed in one such null set. On the complement,
all averaged curve contributions are their absolutely continuous
parts, so the exact path identity Q(t,y_t)=X_t gives

 Q_t m+q[(vbar+G)m+n_ac]=vbar m.

Equivalently, using PSC7,

           q n_ac=(1-q)(vbar-u_eta)m.              (PSC13)

The right side vanishes by PSC11. Nonnegativity of n proves PSC12.
One may first apply an affine time shear making the path-current
components positive, so that their null-set decompositions involve
no cancellation. The identity then transforms back to PSC13.

This argument uses classical derivatives only on the absolutely
continuous part. It does not evaluate an arbitrary a.e. gradient on
the singular current or claim that the singular components vanish.

## PSC6. What remains after this construction

The actual tagged source-cohort current now has all of the following
at once in one deterministic chart: finite mass, exact finite boundary,
a Lipschitz injective physical projection, the bounded source density
PSC10, and the complementary supports PSC11--12. These statements
retain the true source and the true future path.

They still do not close the original target. On q=0 the positive
count component can be invisible to the physical spatial differential.
Singular chart components remain; on 0<q<1 the absolutely continuous
current can even vanish while its boundary has a positive density.
Strong divergence locality on such a vacuum is not automatic, as
CCV demonstrates. A single one-way emission model can also satisfy
the source/cohort geometry while failing the martingale and even
source hypotheses.

A further step must exploit the two-sided diffuse source, the actual
velocity martingale, or a paid nonlinear comparison to control this
specific current. It cannot simply infer receiver density from the
birth density or replace the singular current by its ordinary part.
The full-chart TEC/TTC comparison also remains a separate statement;
PSC constructs a useful alternative chart rather than silently
identifying the two charts' tagged pressure measures.

Supporting versions: SSC direct_separated_source_cohort_current.md,
2e89158b8558371a1dbb67d36855fbd4bcf57466; SEB
3bb950ff8e3d1420af8cdbbfda60522615c84cc2; AES and PPA/WCP in this
window; CCV rank_cone_current_vacuum_countertest.md.
