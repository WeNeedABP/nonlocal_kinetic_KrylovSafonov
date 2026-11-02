# Entrance-age dimension gives the exact leading logarithmic dissipation bill

Date: 2026-11-02. Author: /root/entropy_dissipation.
Status: complete auxiliary derivation; independent review requested.
This sharpens the quantitative entropy gate. It does not prove that
the actual entrance kernels obey a favorable dimension or density bound.

## EDR1. Fixed actual source and the already identified entrance kernel

Use one actual selected scalar bounded-jump whole-graph law, one fixed
source strip I, and the same source measure beta=beta_src^I as JRS.
The coherent finite entrance-age kernel kappa_z on [0,T] satisfies

    g_h(z)=h^(-1) integral exp(-r/h) kappa_z(dr),
    Q(z)=kappa_z([0,T]),    integral Q(z)^p beta(dz)<infinity

for every fixed p<infinity. No source or law changes with h. Let

    M_z(r)=kappa_z([0,r]),        L_h=log(1/h),
    d_-(z)=liminf_(r down to 0) log M_z(r)/log r,
    d_+(z)=limsup_(r down to 0) log M_z(r)/log r.

Use log 0=-infinity, so a kernel with no mass in some neighborhood
of zero has d_-=d_+=infinity. Both dimensions lie in [0,infinity].
This is the local exponent of the cumulative AGE measure, not a
dimension assertion about the physical kinetic law.

## EDR2. An elementary Laplace/exponent theorem

For every finite nonnegative measure kappa on [0,T], with the preceding
notations,

    liminf_(h down to 0) log(1+g_h)/L_h = (1-d_+)_+,
    limsup_(h down to 0) log(1+g_h)/L_h = (1-d_-)_+.       (EDR1)

Proof. The lower estimate is

    g_h >= exp(-1) M(h)/h.                             (EDR2)

It immediately gives the lower bound on the liminf, and by selecting
a sequence realizing d_- gives the lower bound on the limsup.
For the reverse limsup bound fix epsilon>0 and split at
r=h^(1-epsilon):

    g_h <= h^(-1)[M(h^(1-epsilon))+Q exp(-h^(-epsilon))]. (EDR3)

For every finite q<d_-, M(r)<=r^q for all sufficiently small r,
after absorbing an irrelevant constant. EDR3 bounds the limsup by
max(1-(1-epsilon)q,0). Let epsilon decrease to zero and then q
increase to d_-. If d_-=0 the universal bound g_h<=Q/h already
gives the desired upper value one. If d_-=infinity take q arbitrarily
large.

For the reverse liminf bound, take any finite q<d_+ and a sequence
r_n down to zero for which M(r_n)<=r_n^q. Put h_n=r_n^(1+epsilon).
Splitting at r_n gives

    g_(h_n) <= h_n^(-1)[r_n^q+Q exp(-r_n^(-epsilon))].

The resulting liminf is at most max(1-q/(1+epsilon),0). Send epsilon
to zero and q to d_+. The zero and infinite endpoint cases follow as
above. This proves EDR1 without assuming regular variation. The same
argument covers Q=0 directly, when g_h=0.

## EDR3. Source-integrated consequence

For 0<h<=exp(-1),

    0<=log(1+g_h)/L_h <= 1+log(1+Q).

The right side is integrable for beta by the fixed entrance-mass
moments. Thus Fatou and reverse Fatou give

    integral (1-d_+)_+ d beta
      <= liminf [integral log(1+g_h)d beta]/L_h,

    limsup [integral log(1+g_h)d beta]/L_h
      <= integral (1-d_-)_+ d beta.                 (EDR4)

If d_-=d_+=d beta-almost everywhere, dominated convergence yields

    [integral log(1+g_h)d beta]/L_h
          -> integral (1-d(z))_+ beta(dz).           (EDR5)

The leading coefficient on any positive-atom sector is its entire
beta mass. In particular JGI's m0=p theta implies

    liminf [integral log(1+g_h)d beta]/L_h
                                      >= beta({p theta>0}).    (EDR6)

For the fixed actual source used here, beta=p beta_ann and p=j_A/k
is strictly positive beta-almost everywhere, since beta gives no mass
where j_A=0. Thus this sector equals {theta>0} modulo beta-null sets.

An arbitrarily small but fixed positive theta still costs coefficient
one at that phase point. The coefficient is not integral theta d beta
or integral m0 d beta. The atom amplitude changes the bounded or
subleading terms, not this leading logarithmic coefficient. A nonatomic
entrance kernel may also have d=0 and hence coefficient one.

## EDR4. What the exact current identity now requires

JRS7, including the same actual source and both entropy faces, says

    h C_h^psi(I)+h E R_non(I)
        =integral log(1+g_h)d beta-integral m0 d beta+o(1).

Combining this with EDR5 gives the exact normalized balance

    [h C_h^psi(I)+h E R_non(I)]/L_h
        -> integral (1-d)_+ d beta                 (EDR7)

when the age exponent exists almost everywhere. In particular a
uniform upper bound C_h^psi(I)<=C/h forces at least the corresponding
liminf lower bound for h E R_non(I)/L_h. For the usual ASP intervals
with ordinary generic entropy faces, it in fact forces

    h E R_non(I)/L_h -> integral (1-d)_+ d beta.     (EDR8)

Here is the lower-current payment needed for that equality, rather
than silently treating an upper bound as a two-sided estimate. ASP8
for the nonnegative centered entropy gives
h C_h(I)>=-h H_h(a). Its ordinary initial/generic endpoint entropy is
at most C[1+L_h] by conditional Jensen and the real shot-noise entropy
bound ASP18. Thus liminf h C_h(I)/L_h>=0, while the assumed upper
bound gives limsup<=0. For other endpoint conventions retain only
the liminf conclusion until this endpoint payment is supplied.

Without existence of d, EDR4 supplies the corresponding lower and
upper bills for the SUM in EDR7. On every positive-atom sector the
lower bill EDR6 is
unavoidable. JRS and MEL show that no fixed finite collection of
physical bands supplies this diverging payment. Thus proving only
theta<1, a small positive theta, or atom removal on some fraction of
the source cannot by itself discharge the source-sensitive estimate.

EDR8 is necessary, not sufficient: canceling the leading logarithm
does not control a subleading divergent remainder. The original gate
requires a uniform additive constant after scaling by h.

## EDR5. Dimension one still permits a divergent source logarithm

For an explicit deterministic finite nonatomic age measure, take on
0<r<exp(-2) the density

    kappa(dr)=[log(1/r)]^p dr,       p>0,

and zero elsewhere. Its cumulative mass satisfies
M(r)=r[log(1/r)]^p(1+o(1)), so its local age exponent is exactly one.
Changing variables r=hy in the Laplace integral gives

    g_h = integral_0^(exp(-2)/h) exp(-y)
                               [L_h+log(1/y)]^p dy
        = L_h^p(1+o(1)).                            (EDR9)

To justify the limit, split y into (0,1), [1,L_h^2], and the remaining
tail. On (0,1), exp(-y)(1+log(1/y))^p is integrable and dominates the
normalized expression for L_h>=1. On [1,L_h^2], log y/L_h tends to
zero uniformly and the normalized expression is at most one. The
tail is bounded by exp(-L_h^2/2) times a polynomial factor, and tends
to zero. Hence

    log(1+g_h)=p log log(1/h)+o(1),

which diverges although EDR5's leading coefficient is zero. Its total
mass Q is finite and deterministic, so every Q moment is paid. This
is an entrance-kernel calibration only: no actual kinetic realization
or counterexample is asserted.

## EDR6. A sufficient source density gate, with its missing premise

If an actual entrance kernel has, for some fixed r0>0,

    M_z(r)<=L(z) r  for 0<r<=r0,
    integral log(1+L(z)+Q(z)) beta(dz)<infinity,

then integration by parts in the Laplace transform gives

    g_h(z)<=L(z)+[Q(z)/h]exp(-r0/h)

up to an immaterial fixed factor at the cutoff. Consequently
sup_(0<h<=h0) integral log(1+g_h)d beta<infinity for every fixed h0.
JRS7 and R_non>=0 would then give the required upper current bound.
No such cumulative linear-density estimate is established for the
actual source entrance kernel. Neither an absent atom nor a local
age exponent at least one supplies it, as EDR5 demonstrates.

Dependencies: exact entrance representation and Q moments in JRS1--2;
JGI's m0=p theta; exact current/source balance JRS7. Source files:
../2026-11-02-window/current_source_jump_remainder_scale.md
(669d0ae0eef7a3a29a5dceaee6cb05fdf376073b) and
../2026-11-02-window/rank_projected_clock_jump_identification.md
(1f377af301f47e885a6f62f6156351c2dd6d4069).
