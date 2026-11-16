# A kinetic Duhamel gain for literal product forcing

Date: 2026-11-16 UTC. Author: /root/native_information.
Identifier: **DPF26**, version 1.
Status: complete conditional linear-map estimate; independent audit requested.
Dimension: d=1. This does not identify the whole evolved occupation
or its full collision forcing with a product source.

PRA26 proves an endpoint shear estimate at one product birth. Retaining
the actual age integration of a constant kinetic stable reference
improves its full-mark threshold. The resulting spatial block gain is
positive when the source spatial Frostman exponent exceeds
sigma/(1+sigma), rather than sigma. Both the age-dependent Frostman
constant and the source mass are explicit below.

## 1. Product forcing and the exact linear map

Fix 0<sigma<2, a0>0 and a finite physical horizon H. Normalize the
one-dimensional isotropic stable Levy measure by symbol -|eta|^sigma.
Let S_h be the constant kinetic stable semigroup with backward generator

    v partial_x+a0 L_0.

Let eta(v) be a fixed bounded probability density. Let mu_s, 0<s<H,
be measurable finite positive spatial measures and put

    B_s(dx,dv)=mu_s(dx)eta(v)dv.                       (DPF1)

Assume, for one 0<beta<=1 and a measurable C_F(s)>=max{1,mu_s(1)},

    mu_s([x-r,x+r])<=C_F(s) r^beta,   0<r<=1,

    M_1=int_0^H mu_s(1)ds<infinity,
    E_beta=int_0^H C_F(s)mu_s(1)ds<infinity.           (DPF2)

The measures need not be normalized separately. Multiplying a source
by a scalar changes its mass and Frostman constant in these displayed
formulas; no division by small birth-fiber masses occurs.

Let a(s,x,v,w) be measurable, even in w, and bounded by M in absolute
value. It may be signed. Define the projected, zero-initial-data
Duhamel source

    D_a B(t,dx)=proj_x int_0^t S_(t-s)^* L_(a_s)^* B_s ds,

    L_a phi(x,v)=(1/2)int delta_w^2 phi(x,v)a(s,x,v,w)nu_sigma(dw).
                                                               (DPF3)

At first one may restrict physical marks to any finite annulus. Its
exact spatial Fourier representation is

    (D_a B)^hat(t,k)
      =int_0^t exp[-a0 |k|^sigma h^(1+sigma)/(1+sigma)]
          int [cos(hkw)-1]
              int exp[-ikx-ihkv]a(s,x,v,w)B_s(dx,dv)
                                             nu_sigma(dw)ds,
    h=t-s.                                             (DPF4)

This is the kinetic transport phase, not an independently selected
future law. The formula defines an analytic linear map of the stated
source measures. Its kernel, damping and all physical marks are fixed.

For fixed t,k the full mark integral is absolutely dominated by
C M |hk|^sigma mu_s(1), because

    int min((|hk||w|)^2,1)nu_sigma(dw)=C_sigma |hk|^sigma.

Since M_1 is finite and h<=H, the time integral is well-defined.
Thus physical cutoffs can be removed in this exact Fourier formula.

## 2. Statement of the block estimate

Let P_N denote any Fourier restriction/multiplier of absolute value
at most one supported in N<=|k|<2N, N>=1. Then

    ||P_N D_a B||_(L2((0,H) times R))
       <=C M ||eta||_infinity^(1/2) E_beta^(1/2)
                 N^[sigma/(2(1+sigma))-beta/2].        (DPF5)

The constant depends on sigma,a0,beta,H and the Fourier normalization,
not on derivatives, frequency complexity or the physical mark annulus
of a. The age-dependent C_F(s) remains inside E_beta.

Consequently, if

    beta>sigma/(1+sigma),
    0<=alpha<(beta-sigma/(1+sigma))/2,

the projected source is an actual L2 function with

    ||D_a B||_(L2_t H_x^alpha)
       <=C_(H,alpha) M
             [M_1+||eta||_infinity^(1/2)E_beta^(1/2)]. (DPF6)

At equality DPF5 only supplies a uniform dyadic block bound; its
sum is not declared L2. Below the threshold it is still a useful
explicit block estimate, but no positive Sobolev gain is claimed.

## 3. The transposed carrier estimate on one age band

Fix b>0, one source time s and one physical mark w. Set

    g_(s,w)(x,v)=a(s,x,v,w)eta(v),
    A_(s,w)(k,h)=int exp[-ikx-ihkv]a(s,x,v,w)B_s(dx,dv).

The v-Fourier transform satisfies

    A_(s,w)(k,h)=int exp(-ikx)ghat_(s,w)(x,hk)mu_s(dx).

For finite mu_s, the same Gaussian-kernel Schur argument as PRA4/PFC2
gives, for R>=1,

    int_(|k|<=R)|int exp(-ikx)c(x)mu_s(dx)|^2dk
       <=C C_F(s) R^(1-beta)int |c|^2 dmu_s.          (DPF7)

Here C_F(s)>=mu_s(1) pays the outer-distance part of that kernel.
There is no normalization of mu_s inside DPF7.

Changing zeta=hk on b<=h<=2b and N<=|k|<2N gives

    int_b^(2b)dh int_(N<=|k|<2N)|A_(s,w)(k,h)|^2dk
      =int d zeta int_(N<=|k|<2N, b<=zeta/k<=2b)
          (1/|k|)|int exp(-ikx)ghat_(s,w)(x,zeta)mu_s(dx)|^2dk.

Bound 1/|k| by 1/N, enlarge the remaining k-domain to |k|<=2N,
and apply DPF7. Plancherel in v then yields

    int_b^(2b)dh int_(N<=|k|<2N)|A_(s,w)(k,h)|^2dk
       <=C C_F(s)N^(-beta)
                         int |g_(s,w)|^2 dv dmu_s
       <=C C_F(s)N^(-beta) M^2 ||eta||_infinity mu_s(1).
                                                               (DPF8)

Integrating s gives the bound with E_beta. The absence of a power
of b on the right is correct: this is spatial Frostman regularity
and velocity Plancherel, with their roles transposed from PFC7.
The same bounded coefficient is used while h varies. Arbitrary
dependence on w is allowed because DPF8 is proved for each fixed w
before the physical mark integration.

## 4. Complete mark integration and the kinetic age scale

Restrict DPF4 to b<=h<=2b, keeping only h<=t and s=t-h in (0,H).
On the spatial block the damping is at most
exp[-c N^sigma b^(1+sigma)], while

    |cos(hkw)-1|<=C min((Nb|w|)^2,1).

For fixed w, Cauchy--Schwarz in the age integral contributes b^(1/2)
to its L2_(t,k) norm. The change (t,h)->(s=t-h,h) has unit Jacobian;
enlarging its triangular domain only enlarges a nonnegative square.
DPF8 therefore bounds that norm by

    C M ||eta||_infinity^(1/2) E_beta^(1/2)
         b^(1/2) N^(-beta/2) min((Nb|w|)^2,1)
                              exp[-c N^sigma b^(1+sigma)].

Now use Minkowski in the physical mark. Its ENTIRE integral is
C_sigma(Nb)^sigma. Hence

    ||P_N (D_a B)_[b,2b]||_L2
       <=C M ||eta||_infinity^(1/2)E_beta^(1/2)
          N^(sigma-beta/2)b^(sigma+1/2)
                              exp[-c N^sigma b^(1+sigma)].
                                                               (DPF9)

This step does not evaluate an independent-shift potential on a
mark/output diagonal: the actual shift h w and the exact multiplier
cos(hkw)-1 remain together until their full integrable stable bound.

Put b_N=N^(-sigma/(1+sigma)) and decompose all positive ages into
the bands [2^j b_N,2^(j+1)b_N]. At b=b_N the power in DPF9 is

    N^[sigma-beta/2-(sigma/(1+sigma))(sigma+1/2)]
       =N^[sigma/(2(1+sigma))-beta/2].                (DPF10)

The remaining j factor is

    2^[j(sigma+1/2)] exp[-c 2^[j(1+sigma)]],

summable over all integers j. The positive power sigma+1/2 pays
j->-infinity, and the exponential pays j->+infinity. Ages above H
may simply be discarded. Summing the norms proves DPF5.

For |k|<=2, DPF4 gives the bound
|(D_a B)^hat(t,k)|<=C_H M M_1 |k|^sigma. Its L2_(t,k) norm is
at most C_H M M_1. The dyadic square sum of DPF5 then proves
DPF6 in the stated strict range. The same estimates apply before
physical cutoff removal, and the exact Fourier domination plus
Fatou pass them to DPF3. No coefficient derivative is used in this
passage.

## 5. Age-dependent concentration and genuine source normalization

Suppose a family of source measures has mass m_s and a normalized
Frostman constant K_s>=1, so that

    mu_s([x-r,x+r])<=m_s K_s r^beta.

One may take C_F(s)=max{1,m_s,m_s K_s}, giving exactly

    E_beta=int max{1,m_s,m_s K_s} m_s ds.              (DPF11)

If m_s has fixed positive upper and lower structural bounds, this
is equivalent up to such constants to int K_s ds. If m_s is small,
DPF11 is the legal retained formula; an inverse m_s is not inserted.
For a source concentrated on a bounded strip with total rate factor
kappa, retain kappa in m_s and hence in M_1 and E_beta.

The age in a concentration constant is the ACTUAL time elapsed
since the parent/cohort initialization, not the Duhamel age h=t-s.
For example, a bound K_s<=C[1+a(s)^(-beta(1+1/sigma))] contributes
that same factor to DPF11. If a(s) can decrease to zero and m_s
does not vanish, integrability near that endpoint requires
beta(1+1/sigma)<1. This is precisely below the positive-gain
threshold. It must not be ignored. On the native LATER source
strip separated from all initial births by one fixed positive
time, that concentration factor is instead uniformly bounded.

For the particular original even law, CPC supplies a positive
scalar spatial exponent beta<sigma. NLA's bounded whole-prefix
density transfers its upper concentration estimate to the stated
natural-law parent marginals, and the genuine product reset then
has a fixed Student receiver. These provide literal product data
of the form DPF1 on a buffered source strip. They do not, by
themselves, guarantee beta>sigma/(1+sigma). That inequality is an
additional quantitative premise for DPF6.

## 6. What actual evolution has and has not been used

DPF4 keeps the exact constant kinetic stable reference, its physical
age, and the original even mark pairing. Thus the improvement over
PRA's instantaneous energy threshold is an actual time/transport
calculation, not only a static projection argument.

Nevertheless DPF3 is a LINEAR MAP OF PRODUCT FORCING. A full variable-row
forward Duhamel identity has forcing L_(q-a0)^* mu_s with the actual
evolved phase law mu_s; that law need not be mu_s^X tensor eta.
Replacing it by the literal reset source would erase exactly the
old-prior dependence at issue in FBC and the native source ledger.
No such replacement is made here.

A collision applied to a genuine product source, or an independently
identified product part of an exact commutator, can use DPF5 with
its actual coefficient and source constants. The remaining old-prior
and transport-current terms must still be retained. A natural ground
conjugation also changes the operator and receiver weights; its
bounded prefix domination alone is not a transfer of this Sobolev
seminorm. Its exact conjugated equation must be written before
using DPF5 on any corresponding product term.

No native future-curvature term has been canceled in this note.
The next mathematical action is to identify a literal product term
inside the full repeated-birth identity and show how its gain can
be combined with the actual old-prior remainder. The threshold
beta>sigma/(1+sigma) and the time-integrated E_beta are concrete
interfaces for that test.

## Exact provenance

- PRA26 v2, notes/native_product_source_shear_averaging_and_stable_mark_cost.md,
  blob c39f0b41e5cdef92b58a28e7cc2cdd0c39217514: product shear
  endpoint estimate and its stable-mark distinction.
- PFC v2, research/2026-11-14-continuation/notes/projected_frostman_carrier_sobolev_gain.md,
  blob 39a3baa2c6322da24ab522acdcb4b3312ed6f5dc, read completely:
  finite-frequency Frostman--Schur estimate and the earlier Duhamel
  proof with the different dx times singular-velocity mixed carrier.
  DPF8--10 transpose those roles and keep the resulting age power.
- PSK v2, research/2026-11-14-continuation/notes/projected_spatial_krylov_source_and_exact_current_gate.md,
  read completely: exact projected Duhamel/current and the explicit
  warning that marginal concentration is not a mixed carrier norm.
- CPC, blob 02a568f49db741bb2f562391accbba6432551f05, and NLA v2,
  blob a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, at the precise
  concentration, source and prefix scopes recorded in PRA26.
- FBC, blob f365163bbcd0e11eee275c8eab692cdbf229a6d2, read completely:
  already paid product-tested binary current and the distinct old-prior
  cross term. DPF does not reassign that term to a product measure.

The new bound DPF5--6 and the stated source-age threshold await a
separate written review.
