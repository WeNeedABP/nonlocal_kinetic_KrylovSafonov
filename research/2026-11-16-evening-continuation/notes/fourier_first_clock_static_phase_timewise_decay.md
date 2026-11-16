# The first true clock gives timewise decay for static phase rows

Date: 2026-11-16 UTC. Author: /root/fourier_contrast.
Identifier: **FST26**, version 1.
Status: complete auxiliary candidate conditional on the FHR26 lemmas;
independent audit requested.

For time-independent Fourier phase rows, the FIRST waiting age is a
better retained parameter than observation time. Its coefficient in
the velocity frequency stays exactly equal to the initial spatial
frequency through every later interaction. This yields pointwise-in-
positive-time Fourier decay at every strict amplitude ratio, still
without a spatial lattice sum or a common-law overlap conclusion.

## 1. Exact static class and statement

Fix d>=1, 0<sigma<2, a0>0, and |epsilon|=kappa<a0. Use

    q(x,v,w)=a0+epsilon sum_j 1_(B_j)(w)
                              cos(n_j.x+zeta_j.v),      (FST1)

with finitely many disjoint even physical mark sets of finite total
stable intensity, n_j in Z^d, zeta_j in R^d, and the full baseline
on every other mark. This is a TIME-INDEPENDENT row. Its phase labels
are not the outgoing-time labels in FHR26's main statement.

Let Phi(t;n,eta) be the actual full-law characteristic function from an
initial finite measure of total variation M. There is alpha>0 depending
only on d,sigma,a0,rho=kappa/a0<1 such that, for every h>0,

    sup_(t>=h) |Phi(t;n,0)|
       <= C_h M |n|^[-alpha/(1+sigma)]
                            (1+log|n|)^(alpha/sigma),  |n|>=2.
                                                            (FST2)

Any strict smaller power of |n| can absorb the logarithm. The statement
is uniform over all finite mark sets and phase frequencies in FST1.
The unperturbed case follows directly from the free kinetic multiplier.

We use the elementary Hardy inequality FHR5 and the exact channel
split FHR14 from FHR26 v1, blob
`25e41ea8f0be6185da6a0e23cf4d4edb15ab789b`. No conclusion about
unrestricted measurable coefficients is imported from those lemmas.

## 2. The first clock and its normalized mark channel

Write N=|n| and

    L=N^[-sigma/(1+sigma)].

Before the first interaction the auxiliary positive frequency process
has velocity frequency a n at backward age a. Its first FULL stable
clock has density

    g_N(a)=a0 N^sigma a^sigma
              exp[-a0 N^sigma a^(1+sigma)/(1+sigma)] 1_(a>0)
           =L^(-1) g(a/L),
    g(u)=a0 u^sigma exp[-a0 u^(1+sigma)/(1+sigma)]1_(u>0).
                                                            (FST3)

This density has mass one. We retain a as the continuous parameter
being estimated; it is not placed in the data history or optimized
after a phase label is selected.

Given a, the first physical mark has the normalized distribution

    Q_(a n)(dw)=[1-cos((a n).w)]nu_sigma(dw)/|a n|^sigma.
                                                            (FST4)

For nonzero eta and any 0<gamma<min(1,sigma), the cosine difference
estimate FHR9 and the difference of the normalizing powers give

    ||Q_eta-Q_eta'||_TV,L1
       <=C_gamma min(1,(|eta-eta'|/|eta|)^gamma).        (FST5)

For close eta' subtract the two numerators and then the two reciprocal
normalizers; FHR9 controls both terms at scale |eta|. For non-close
eta' the probability bound 2 suffices. This is a direct normalized-
mark calculation, not a claim that conditioning FHR8 on its clock
automatically preserves that estimate.

Along eta=a n it is exactly the relative-distance channel of FHR11
with root zero. Thus FHR14 applies to the joint densities g_N(a)Q_(an).
After the independent rho gate, the fixed physical mark restriction
and the one-half signs, the integrated fractional seminorm is at most
rho(1+C0 alpha)D_alpha(g_N).

The scalar g has integrable derivative: near zero its derivative is
O(u^(sigma-1)), and at infinity it decays exponentially times a power.
Consequently, using

    ||g(.+r)-g||_1<=min(2,|r| ||g'||_1),

one gets, for 0<alpha<=1/4,

    alpha D_alpha(g)<=C,
    D_alpha(g_N)=L^(-alpha)D_alpha(g).                  (FST6)

No conditional velocity moment or physical source density is used.

## 3. Exact cancellation of the first age in every prefix

Let the first interaction occur at age a. After j interactions, write

    b_r=a+d_r, d_1=0,
    d_r=c_2+...+c_r for r>=2,
    S=sum_(r<=j) e_r n_(j_r),
    Z=sum_(r<=j) e_r zeta_(j_r), H=n+S.

The static physical Fourier shift at interaction r is exactly
(e_r n_(j_r),e_r zeta_(j_r)). Free transport thereafter adds
(b-b_r)e_r n_(j_r) to its velocity frequency. At the current age
b=a+d_j the actual frequency is therefore

    eta_j(a)=b(n+S)+Z-sum_(r<=j) b_r e_r n_(j_r)
            =a n+A_j,
    A_j=d_j H+Z-sum_(r<=j)d_r e_r n_(j_r).              (FST7)

Here A_j and H depend on the retained signs, labels and subsequent
waiting gaps, but are INDEPENDENT of the parameter a. In particular
the coefficient of a is n, regardless of how physical scales are
permuted, revisited or mismatched to phase frequencies.

At the next true gap c, the incoming frequency is eta_j(a)+cH,
so its exact clock/mark channel is FHR7 with eta_j(a) and H. FHR14
again applies uniformly to this affine dependence on a. No independent
clock domination replaces the conditional law.

Let f_Hist(a) be the unnormalized a-density after j>=1 interactions.
Its data retain the first physical mark/sign and all subsequent
clock/mark/sign choices, but not a. With

    r_alpha=rho(1+C0 alpha)<1,

the recursive bound is

    int_(j-history data) D_alpha(f_Hist)
                     <=r_alpha^j D_alpha(g_N),
    int_(j-history data) int f_Hist(a)da <=rho^j.        (FST8)

Increase C0 if necessary to cover both the normalized first-mark
channel FST5 and the complete later-clock channel FHR8. Their near-one
norms are of the same form, so a positive structural alpha exists for
EVERY fixed rho<1.

## 4. The real finite horizon and a long interval

Fix t>=h, an integer J>=1 and ell=h/J. On an auxiliary path alive
at backward age t, either at least J interactions have already occurred
or some interval before them, including the initial and final free
intervals, has length at least ell. This is applied to the actual
ordered path BEFORE dropping any age constraint.

The probability of at least J retained interactions is at most rho^J.
The possibility that the initial free interval has length at least ell
has probability

    exp[-a0 N^sigma ell^(1+sigma)/(1+sigma)].            (FST9)

For a later prefix j>=1, the probability of a next full-clock gap at
least ell is

    exp[-a0 int_0^ell |eta_j(a)+uH|^sigma du]
       <=exp[-c ell |a n+A_j|^sigma].                 (FST10)

At this stage the true constraint a+d_j<t may be discarded only as
a positive upper bound on the union of events. As in FHR26, no small
fractional norm of this horizon indicator is claimed.

Set T_Hist=-(A_j.n)/N^2. Then
|a n+A_j|>=N|a-T_Hist|. The same elementary exponential bound and
fractional Hardy estimate used in FHR23 give

    int f_Hist(a) exp[-c ell |a n+A_j|^sigma]da
       <=C alpha N^(-alpha)ell^(-alpha/sigma)
                                             D_alpha(f_Hist).

The center can depend on the complete retained history. Sum FST8 and
use FST6. The exact positive frequency survival probability obeys

    P(alive at age t)
       <=rho^J+exp[-c N^sigma(h/J)^(1+sigma)]
          +C r_alpha/(1-r_alpha)
             N^[-alpha/(1+sigma)] (J/h)^(alpha/sigma).  (FST11)

The factor N^[-alpha/(1+sigma)] is precisely
N^(-alpha)L^(-alpha). Thus the first real waiting-age scale is paid,
rather than replaced by an arbitrary common interval.

Choose J proportional to 1+log N so rho^J is smaller than the final
power. The exponential term is then smaller than every fixed inverse
power for large N. Taking absolute values of the actual Fourier words
bounds them by M times this auxiliary survival probability and proves
FST2. All bounds use only t>=h; the auxiliary static-row process is
itself independent of the observation horizon.

## 5. Scope and remaining spatial column problem

This is timewise single-mode decay for a static Fourier-measure proper
class, with a genuine all-order contraction. It does not assume that
the Fourier frequencies follow the mark scales. It keeps the actual
first age and every later conditional clock, rather than factoring a
coefficient after a phase shift.

FST2 does not imply a spatial L2 density in arbitrary d, nor overlap
between two actual rows or colors. A direct lattice sum loses the
number of spatial modes, exactly as for FHR26. Its new point is the
identity FST7 and the resulting positive-time rather than time-averaged
mode bound. Neither a full phase density nor a nonsingular velocity
law is asserted; singular invariant velocity laws are compatible with
this spatial conclusion.

The next constructive issue remains a spatial column norm compatible
with the near-one fractional history contraction. FST7 gives a common
first-clock slope for that investigation, but no such norm is proved
here.
