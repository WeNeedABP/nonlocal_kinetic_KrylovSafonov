# Common Hunt continuation: physical information and actual source dissipation

Date: 2026-11-09 UTC. Authors: `/root` (physical reverse-martingale
identity and requested scope) and `/root/cohort_decoder` (reconstruction,
source interlacing, and density-free birth identity).
Abbreviation: HPI.
Status: **proved auxiliary information identities; independent audit
requested.** The source-clock observation below is retained explicitly.
No ordinary-posterior receiving trace or spatial overlap is asserted.

Frozen inputs: FPR `7c1ff7b4ed5a69584c75f81e158f04698308def3`, its
audit `7b5937872c29589b921b3048a48f503e08561798`; FSA
`673f720a5ed36f6f03816bd46e9f9504ac385afc`, its audit
`a0595710d520049751a0d724fc8f3547ad2d7da9`. FSA's small native estimates
are used for the prescribed near-bit tagged mixture, not for arbitrary
births. All-birth existence supplies the common continuation kernels.

## 1. Physical information decreases under the common phase continuation

Let I in {0,1} be the immutable initial tag. Use either one FPR common
Hunt family, or its FSA deterministic-source perturbation, from the
prescribed joint initial law. Write Z_t for the actual phase and

    b_t(Z_t)=E[I | Z_t],
    r_phys(t)=E[(I-b_t(Z_t))^2].                         (HPI1)

The conditional expectation is only needed modulo the actual phase
marginal at that deterministic time. A jointly measurable version can
be selected from the Borel family and the initial mixture when needed;
no value on a receiving null set is used below.

Fix T on the actual finite strip, including FSA's genuine terminal
extension if T=L. Set

    G_t=sigma(Z_u : t<=u<=T),

with completion under the tagged mixture. Since the SAME phase family
is used for either tag, the Markov property gives

    E[I | G_t]=E[I | Z_t]=b_t(Z_t).                    (HPI2)

Indeed condition first on the initial tag and the phase history up to
t: the conditional future is the common birth kernel from (t,Z_t),
independent of I. Cylinder functions and a monotone class prove HPI2.
The deterministic-time Markov property suffices here. It is available
at the FSA endpoint by its actual terminal construction.

The fields G_t decrease with t, so B_t=b_t(Z_t) form a reverse
martingale at deterministic times. For s<t,

    r_phys(t)-r_phys(s)=E|B_s-B_t|^2>=0.              (HPI3)

More precisely, for EVERY finite deterministic partition
0=t_0<...<t_n=T, the reverse increments are orthogonal and

    sum_(j=0)^(n-1) E|B_(t_(j+1))-B_(t_j)|^2
                  =r_phys(T)-r_phys(0).              (HPI4)

For example E[B_s B_t]=E[B_t^2], and
r_phys(t)=E[I^2]-E[B_t^2], which proves both assertions without a
phase density, a generator chain rule, or temporal regularity of b.
The exact expression for a single increment is also

    r_phys(t)-r_phys(s)
       =E Var(b_s(Z_s) | Z_t).                         (HPI5)

If F(t,z)=clip_[0,1] U(t,z), the direct FPR/FSA native bound gives

    0<=r_phys(t)<=E[(I-F(t,Z_t))^2]
                    <=E|I-F(t,Z_t)|<=C D_tilde,
    D_tilde=D_alpha(T_*)+e(T_*).                       (HPI6)

Thus the ENTIRE deterministic-partition physical information loss in
HPI4 is at most C D_tilde. For fixed finite T_* and FPR's summable
epsilon this is O(alpha+alpha^2), with the inherited D_alpha convention.
The statement does not identify reverse-martingale increments at
forward source stopping times with evaluations of an arbitrary b_t
version.

## 2. The actual added source admits an interlacing representation

Work first on a strict prefix [0,T], T<L, so

    F_T=int_0^T f(t)dt<infinity,
    h(t,w)=f(t)g_t(w),      int g_t(w)dw=1             (HPI7)

on {f>0}; choose g arbitrarily when f=0. Here h is FSA's
deterministic even additive source and obeys its summed stable-amplitude
margin. Let P_(s,t) be the SELECTED old FPR Hunt kernels. Define the
actual source kernel

    G_t((x,v),d(x',v'))
          =delta_x(dx') g_t(v'-v)dv'.                 (HPI8)

The following representation is important because uniqueness for the
q_epsilon martingale problem is not assumed. Independently sample an
inhomogeneous Poisson clock C with rate f(t). Given its ordered times
0<S_1<...<S_N<=T, run the selected P kernels between consecutive
times, and at S_j apply G_(S_j). Marks are sampled by G and are NOT
revealed as part of C. Continue from every true receiving phase using
the same selected P family. This interlaced phase law agrees with the
FSA phase-likelihood perturbation of that selected family.

Here is a direct verification. In FSA8 put

    p(t,z,w)=h(t,w)/[q_epsilon(t,z,w)nu(w)].

The nonnegative product expands as a sum over all finite ordered
subsets of actual old jumps:

    product_(r<=T)(1+p_r)
      =sum_(n>=0) sum_(r_1<...<r_n<=T) product_j p_(r_j).
                                                               (HPI9)

Monotone convergence justifies this even with infinitely many old
small jumps; sum p has finite expectation on the strict prefix.
Apply the old actual jump compensator at the first selected jump,
use the old strong Markov property at its true POST state, and iterate.
The factor q_epsilon nu in the compensator cancels p. For every bounded
nonnegative path cylinder the n-th term is therefore exactly its
interlaced expectation integrated against

    exp(-F_T) product_(j=1)^n f(s_j)ds_j,
                       0<s_1<...<s_n<T.              (HPI10)

Pre-jump segments use the old selected P law, and each selected jump
uses g_(s_j). Iterated compensation can equivalently first be performed
after bounding jump amplitudes/counts and then passed by monotone
convergence. The endpoint at a selected jump is always its true
receiving phase. Formula HPI10 is the Poisson ordered-time law. Summing
n proves the asserted equality for cylinders, then for the path law.
This argument identifies the SPECIFIC multiplicative perturbation;
it does not infer equality merely from a shared generator.

In particular C is independent of the initial tagged phase. Given
its full prefix time sequence, all intervening phase channels and
all source channels are common to both tags. Future clock times do
not change the conditional law of the phase before those times;
the interlacing construction makes that assertion exact.

## 3. A density-free sum of genuine birth information losses

For a finite positive tagged measure pair mu_0,mu_1, write
mu=mu_0+mu_1 and

    b=dmu_1/dmu,
    r(mu_0,mu_1)=int b(1-b)dmu.                        (HPI11)

For any common probability kernel G put nu_i=mu_i G, nu=mu G,
and beta=dnu_1/dnu. The exact common-measure identity is

    r(nu_0,nu_1)-r(mu_0,mu_1)
       =int mu(dz)G(z,dz') [b(z)-beta(z')]^2>=0.        (HPI12)

Proof: under the joint measure mu(dz)G(z,dz'), the conditional mean
of b(z) given z' is beta(z'). Expand the square and use preservation
of each tag mass. Both scores are defined on their OWN incoming or
receiving marginal; no Lebesgue density and no cross-marginal score
evaluation are required. This remains valid if one tag has zero mass.

Condition now on C=c. Let mu_j^- be the tagged conditional phase
law just before S_j, and mu_j^+=mu_j^- G_(S_j) just after it. Write

    D_j(c)=r(mu_j^+)-r(mu_j^-)
       =int mu_j^-(dz)G_(S_j)(z,dz')
                          [b_j^-(z)-beta_j^+(z')]^2.  (HPI13)

All source marks remain unobserved. Each ordinary P segment is also
a common Markov channel and has nonnegative Bayes-risk increase.
Telescoping over the actual alternating sequence gives

    sum_(j=1)^N D_j(c)
       <=r_C(T)-r_C(0),
    r_C(t)=E[(I-E[I | Z_t,C])^2 | C=c].               (HPI14)

The clock is initially independent, so r_C(0)=r_phys(0). More
importantly the common native predictor F is admissible even when
C is observed. Averaging HPI14 gives

    E sum_(S_j<=T) D_j(C)
       <=E r_C(T)-r_phys(0)
       <=E[(I-F(T,Z_T))^2]
       <=C D_tilde.                                   (HPI15)

No additional source-rate factor multiplies the native error.
This is a sum over actual births, retaining their whole past source
clock and their true POST phases.

There is also an exact compensator form. Just before t let mu_t^C
be the conditional tagged phase law given the past source times,
with no source mark revealed. The interlacing construction makes
this a predictable random measure kernel after the usual measurable
version choice. Set

    D_G(mu)=r(mu G)-r(mu).

The exogenous Poisson compensator and HPI13 imply

    E sum_(S_j<=T) D_j(C)
          =E int_0^T f(t) D_(G_t)(mu_t^C)dt
          <=C D_tilde.                                (HPI16)

This formulation can also be taken as the ordered-time integral
HPI10, avoiding a separate stochastic-kernel version theorem.
The functional at t uses only the past clock, not its future. Thus
the same nonnegative quantities are consistent on all strict
prefixes. If int_0^L f=infinity, apply HPI15--16 on T_n increasing
to L and use monotone convergence. FSA's uniform direct native
bound gives

    E sum_(S_j<L) D_j(C)
       =E int_0^L f(t)D_(G_t)(mu_t^C)dt
       <=C D_tilde,                                   (HPI17)

although there can be infinitely many genuine source births. No
terminal Radon--Nikodym density or terminal likelihood uniform
integrability is used. The phase endpoint is FSA's actual limit.

## 4. The precise remaining receiving and observation issues

HPI4 is an UNCONDITIONED physical-phase identity. HPI15--17 retain
the added source CLOCK as an observation; they concern the conditional
incoming posterior b_j^- and its true common-channel receiving
posterior beta_j^+. Neither is silently replaced by the ordinary
physical b_t at a receiving point. Hiding C can increase Bayes risk;
independence of C from the initial tag does not make that increase zero
after conditioning on the phase or its spatial projection.

In particular no formula is asserted here of the form

    int dt mu_t(dz) h(t,w)dw
                    [b_t(z+w)-b_t(z)]^2<=C D_tilde.   (HPI18)

To obtain that stronger ordinary-posterior formula one must construct
a receiving version/trace and prove its compatibility with the physical
reverse posterior and the actual common jump compensator. Ordinary
dt mu_t-a.e. definition of b_t alone is insufficient: a true POST Palm
measure is a different measure. For general Hunt jump processes those
measures need not be absolutely continuous relative to each other
(a reset to a boundary followed immediately by deterministic motion
illustrates the issue). This diagnostic does not assert failure of
domination for the present even stable-comparable additive class; the
needed identification simply has not been proved here.

Likewise the safe deterministic partitions in HPI4 do not by themselves
justify evaluation at forward source stopping times or removal of C
from HPI17. The proved gain is monotone physical information with a
paid total temporal square variation, plus a separately paid infinite
sum of actual common-source birth information losses. Quantitative
same-time spatial communication remains unresolved.
