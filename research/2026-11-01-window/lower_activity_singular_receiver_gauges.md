# Singular finite receivers: logarithmic and arbitrary slow source costs

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: written auxiliary theorem, pending independent reconstruction.
This extends LRC using a different finite receiver. The unmarked physical
law is unchanged. All claims retain the ordinary-law and all-mark scope
of LRC; no complete-clock conditioning or strict contraction is asserted.

## SRG1. The receiver is auxiliary and may be singular

Use LRC's actual bounded-jump stable law, fresh thinning seeds, and fixed
Borel carrier S. Retain its notation sigma, p_t(w), A_t, J_h, Q_T, C_h,
c_h, rho, mu and b_h. The sole change is the compact probability density
Gamma. It need only be measurable and integrable. If

    sup_(0<|w|<R0) Gamma(w)|w|^(d+sigma)<infinity,

choose q>0 small enough that
`p_t(w)=q Gamma(w)|w|^(d+sigma)/k_t(w)<=1` for every actual row. The
selected channel has predictable intensity q Gamma(w)dw dt and total
rate q. Its compact support gives every endpoint moment and the fixed
rational-observation moderation needed by the receiving-source bound.

The identities

    E exp(a Q_T)<=exp[qT(exp(a)-1)],
    c_h(t)>=(1/2)exp(-Q_T)J_h(t),
    b_h=E[c_h/h | retained observation]

are unchanged. Here the observation must retain membership in S. For a
spatially blurred source use the separate denominator splitting below.

Let

    psi_t(z)=integral (1-exp(-z p_t(w)))
                                k_t(w)|w|^(-d-sigma)dw.

If `psi_t(z)>=c Phi(z)` uniformly in the actual incoming history for
z>=z0, LRC's blockwise killing calculation gives

    E integral_h^T A_t exp(-z J_h(t))dt
                 <=min(T,C(T/h+1)/Phi(z)).             (SRG1)

Everything below follows from this SAME actual-law estimate.

The estimates also apply to the exponentially discounted cohort used in
RDG. Its pathwise weight is

    Z_h^exp(t)=h^(-1)sum_(u<=t,selected)
                      exp(-(t-u)/h) A_u W_(u-)/2.

For t>=h it is at least e^(-1) C_h(t)/h. Consequently its observed density
dominates e^(-1) times the rectangular recent density. Every inverse
moment below changes by at most e^p, and every source negative logarithm
by at most the source mass. The source time restriction is unchanged.

## SRG2. Power singularities replace the dimension by an arbitrary beta

Fix beta>0 and choose a compact radial receiver satisfying

    Gamma(w) comparable to |w|^(-d+beta),  0<|w|<R0/2.

Then p_t(w) is comparable to |w|^(sigma+beta) near zero. Integrating
where `z p_t(w)>=1` gives

    psi_t(z)>=c z^theta,       theta=sigma/(sigma+beta). (SRG2)

The proof of LRC applies with this new theta. For every 0<p<theta,
after any common observation retaining the exact physical carrier,

    integral_S b_h^(-p)drho <=C_p h^(-p beta/sigma).    (SRG3)

The same holds for r_h=dnu_h/dmu up to fixed constants. In particular
the logarithmic source coefficient is beta/sigma, not d/sigma. Receiver
constants may depend on beta; beta is fixed before h tends to zero.

## SRG3. A log-integrable receiver gives an iterated logarithm

Fix beta>0. A compact radial density may instead satisfy

    Gamma(w) comparable to
       |w|^(-d)[log(e R0/|w|)]^(-1-beta), 0<|w|<R0/2. (SRG4)

It is integrable at zero, and its mass in a ball of radius r is
comparable to `[log(e R0/r)]^(-beta)`. Also

    p_t(w)<=C |w|^sigma [log(e R0/|w|)]^(-1-beta).

For large z take r_z=R0 z^(-2/sigma). Then z p_t(w)<=1 on |w|<=r_z,
after increasing the fixed lower threshold for z. On that ball use
`1-exp(-z p)>=z p/2`; the factor k_t cancels from p_t times the original
jump intensity. Thus

    psi_t(z)>= (qz/2) integral_(|w|<=r_z)Gamma(w)dw
                         >=c z/[log(e+z)]^beta.       (SRG5)

The small marks, rather than the largest mark, give the extra logarithm
in this estimate. Using only an annular no-jump event loses that factor.

Equation SRG1 now reads

    E integral_h^T A_t exp(-z J_h(t))dt
       <=min(T,C(T/h+1)[log(e+z)]^beta/z).             (SRG6)

For 0<p<1, split the Mellin integral at
`z_h=K h^(-1)[log(e/h)]^beta`, with K fixed sufficiently large. The
integral below z_h is at most C T z_h^p. Above z_h, the elementary bound

    integral_(z_h)^infinity z^(p-2)[log(e+z)]^beta dz
       <= C_(p,beta) z_h^(p-1)[log(e+z_h)]^beta

follows by z=z_h u and the integrability of
`u^(p-2)(1+log u)^beta`. Since `log(e+z_h)<=C_beta log(e/h)`, this proves

    E integral_h^T A_t J_h(t)^(-p)dt
                     <=C_p h^(-p)[log(e/h)]^(beta p). (SRG7)

In the fresh-product Holder step choose a>1 with pa<1. The exponent pa
in SRG7, followed by the a-th root, preserves beta p. Therefore

    integral_S b_h^(-p)drho
                       <=C_p [log(e/h)]^(beta p),  0<p<1. (SRG8)

The final posterior Jensen step is identical to LRC. This is a genuine
fixed-age inverse moment under the actual law, not an estimate on an
unweighted reference process.

## SRG4. Exact source coefficients, uniform under spatial blur

All source integrals here are over h<t<T, or over one fixed interior
time band with h below its left endpoint. Keep the fixed rational
velocity observation. Let m be the observed whole population, m_S its
restriction to S, and n_S the corresponding restriction of the observed
recent population. Suppose the compact receiving source satisfies

    S_R<=C_R m_S,       L=mass(S_R)>0.                 (SRG9)

Write e for any common spatial Gaussian observation, including e=0;
set a_e=(m_S)_e. Then S_R,e<=C_R a_e and n_e>=(n_S)_e. Split

    log_-(n_e/m_e)
      <=log_-((n_S)_e/a_e)+log(m_e/a_e).               (SRG10)

The convex perspective of the inverse power gives

    integral a_e [((n_S)_e/a_e)^(-p)]
                                  <=integral m_S(n_S/m_S)^(-p).

Apply Jensen's logarithm under the SOURCE probability S_R,e/L. If
the right side is bounded by C A(h)^p, then

    integral S_R,e log_-((n_S)_e/a_e)
                         <= L log A(h)+C_(L,p,C_R).   (SRG11)

For the second term in SRG10, another logarithmic Jensen estimate gives

    integral S_R,e log(m_e/a_e)
                     <= L log[C_R mass(m)/L],          (SRG12)

because S_R,e/a_e<=C_R. A harmless larger nonnegative constant can be
used if desired. Thus the leading coefficient is independent of the
source-domination constant C_R. In particular,

    sup_e integral S_R,e log_-(n_e/m_e)
      <= (beta/sigma)L log(1/h)+C       for SRG2,

    sup_e integral S_R,e log_-(n_e/m_e)
      <= beta L log log(e/h)+C          for SRG3.       (SRG13)

At each fixed h, the inverse power supplies uniform integrability for
the first term in SRG10. The classifier term has uniform exponential
tails under the source because S_R,e<=C_R a_e<=C_R m_e. Therefore the
ordered spatial observation removal is legitimate at each fixed h.

These estimates also bound the relative entropy of the normalized
receiving source with respect to the normalized recent measure, up to
the already bounded source-to-whole entropy and normalization constants.
They do not bound the reverse recent-to-whole entropy uniformly in h.

## SRG5. A general gauge with arbitrarily slow divergence

Let scriptL:[1,infinity)->[1,infinity) be C1, nondecreasing and unbounded,
with scriptL(1)=1 and

    0<=z scriptL'(z)/scriptL(z)<=1/4,
    z scriptL'(z)/scriptL(z)->0 as z->infinity.         (SRG14)

Define a radial probability receiver by its ball masses

    F(r)=1/scriptL((R0/r)^(sigma/2)),     0<r<=R0,
    Gamma(w)=F'(|w|)/[surface(S^(d-1)) |w|^(d-1)].     (SRG15)

The total mass is F(R0)-F(0)=1. The density is nonnegative and measurable;
it may vanish on radial intervals, which causes no difficulty. Writing
`y=(R0/r)^(sigma/2)` gives explicitly

    Gamma(w)=sigma/[2 surface(S^(d-1))]
                  r^(-d) y scriptL'(y)/scriptL(y)^2.

Hence Gamma(w)r^(d+sigma)<=C r^sigma. A sufficiently small fixed q,
chosen using lambda,R0,d,sigma, makes p_t(w)<=1 for every admissible
row. It also gives p_t(w)<=C r^sigma. With r_z=R0 z^(-2/sigma), the
same small-mark calculation as SRG5 proves

    psi_t(z)>=c z/scriptL(z),             z>=z0.       (SRG16)

Define z_h by

    z_h/scriptL(z_h)=K/h,                               (SRG17)

for a fixed sufficiently large K and small h. The left side is strictly
increasing, since its logarithmic derivative is at least 3/4. For each
fixed 0<p<1 choose eta<(1-p). By SRG14, for z>=z_h and h sufficiently
small,

    scriptL(z)/scriptL(z_h)<=(z/z_h)^eta.

Insert SRG16 in SRG1 and split Mellin at z_h. The tail is bounded by

    C(T/h)scriptL(z_h)z_h^(p-1)/(1-p-eta)
      = C T z_h^p/K.

The lower piece is also C T z_h^p. Repeating the fresh-product Holder
step at an exponent pa<1 and then posterior Jensen gives

    integral_S b_h^(-p)drho
                           <=C_p scriptL(z_h)^p,     0<p<1. (SRG18)

Only fixed constants change when replacing rho by mu. The source
calculation SRG10--12 then yields

    sup_e integral S_R,e log_-(n_e/m_e)
                          <=L log scriptL(z_h)+C.     (SRG19)

The estimate is uniform over the measurable history dependence of the
original row. The receiver and q are fixed before h tends to zero.

For clarity, this permits ARBITRARILY SLOW cost relative to a prescribed
diverging rate. Let g(h)>0 be nonincreasing as h increases and tend to
infinity as h decreases to zero. One can choose scriptL satisfying
SRG14 with

    log scriptL(z)<=sqrt(g(z^(-1/2)))                  (SRG20)

for all sufficiently large z. An elementary construction chooses an
increasing unbounded piecewise-linear function b(y) below
sqrt(g(exp(-y/2))), with slopes tending to zero and bounded by 1/4,
then smooths below that bound and puts scriptL(z)=exp(b(log z)).
Constant shifts near z=1 arrange scriptL(1)=1. Such b exists by taking
successively longer intervals before raising its value by one; the
upper bound tends to infinity.

SRG14 implies scriptL(z)<=z^(1/4). By SRG17,
`h=K scriptL(z_h)/z_h<=K z_h^(-3/4)<=z_h^(-1/2)` for small h. Thus
monotonicity of g and SRG20 imply

    log scriptL(z_h)<=sqrt(g(h))=o(g(h)).              (SRG21)

Consequently one fixed compact integrable receiver can make the source
negative-logarithm cost o(g(h)) for ANY rate g specified in advance.
Constants and the source itself may depend on that chosen receiver.

## SRG6. What has and has not been gained

1. The exact finite-activity FAD pathology is excluded for these all-mark
   cohorts: the fixed-h source logarithm is finite, and its possible
   growth can be made logarithmic, iterated-logarithmic, or slower.
2. The physical unmarked law is unchanged. The auxiliary retained birth
   source, its recent cohort, W, and the comparable whole population do
   depend on the receiver. In particular the escape rate and the entropy
   divergence rate of that new cohort are not held fixed by SRG21.
3. The prescribed growth g must be chosen before defining that receiver.
   Choosing g to be the as-yet unknown entropy divergence of its own
   resulting cohort would be circular.
4. Fixed positive transverse acceptance still deletes all sufficiently
   small increments on a hyperplane carrier. Its killing symbol remains
   bounded, so none of SRG2--21 transfers to that numerator by simply
   discarding unaccepted events.
5. Revealing the entire non-A clock may reveal information about the
   fresh marking seeds. The posterior product argument here is ordinary
   law, with the exact raw physical carrier retained. It must not be
   silently upgraded to RDG's complete-clock labeled current.
6. ZTD's coefficient-one discounted-entropy identity remains. A smaller
   receiving-source negative-logarithm cost alone does not subtract any
   part of that coefficient. The target theorem is still unresolved.

The concrete next use is to compare these adjustable source costs with
a separately proved SAME-LAW lower entropy or upper escape rate, while
keeping the receiver dependence explicit. A frozen-prior or a different
cohort's rate cannot be substituted without a proved comparison.

## Verification inputs

LRC supplies the actual jump-killing method and fresh-seed formulas.
The accompanying independent LRC audit reconstructs its ordinary-law
scope and leading source coefficient. All new singular-receiver formulas
are proved above from the actual compensator; no external regularity or
density theorem is used. No whole-proof audit of the original target is
claimed.
