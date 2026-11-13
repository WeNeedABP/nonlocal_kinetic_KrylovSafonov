# A one-sided logarithmic-kernel barrier and the exact upper scale boundary

Date: 2026-11-13 UTC. Author: /root/current_bound.
Abbreviation: LKB, version 2.
Status: proved auxiliary signed scale inequality; independent audit requested.
The upper dilation boundary is still unpaid. No target theorem is claimed.

This is a genuine improvement over the generic C B/tau current bound
for an instantaneous unrevealed logarithmic additive-source mixture.
The physical heterogeneous current is charged to its LOWEST scale
loss with a coefficient that can be made small. The complete moving
scale ledger then leaves one explicit UPPER scale loss.

## 1. A normalized logarithmic spatial kernel

Write m=d+sigma, 0<sigma<2, and use
Gamma(y)=c_G<y>^(-2m), Gamma_s(y)=s^(-d)Gamma(y/s).

Fix a structural tau_*>=e, 0<tau<=1, and A>=1. Set

 Z=log(tau_*/tau)>=1,
 a=A tau^(1+1/sigma),  b=A tau tau_*^(1/sigma),
 H_(tau,A)(y)=(sigma/Z)int_a^b Gamma_s(y)ds/s
             =(1/Z)int_0^Z Gamma_(b e^(-r/sigma))(y)dr.   (LKB1)

Thus H is a probability density and b/a=exp(Z/sigma).
The parameter A is fixed along a characteristic. Constants below
are independent of A,tau,Z unless explicitly indicated.

For r=|y|, direct substitution u=r/s gives

 H(y) comparable to
  Z^(-1)(r max a)^(-d),                  r<=b,
  Z^(-1)b^(2m-d)r^(-2m),                 r>=b.           (LKB2)

At r=0 use the integral of s^(-d-1). On a<=r<=b, the
u integration interval contains 1 and has logarithmic length
Z/sigma>=1/sigma, so one of its two sides contains a fixed
interval next to 1. This proves the uniform lower comparison.
For r>=b integrate the power s^(2m-d-1).

For j=1,2 the Student relative derivatives also give

 |D^j H(y)|<=C(a+|y|)^(-j)H(y).                         (LKB3)

Indeed each integrand satisfies the stronger bound
C(s+|y|)^(-j)Gamma_s(y), and s>=a. Consequently H is comparable
to H(y) throughout every ball of radius (a max |y|)/8 about y.

In particular, for R>=8 and R a<=r<=b,

 int_(|z|<r/4) H(z)dz >=(c/Z)[log(r/a)-C].              (LKB4)

This logarithmic incoming mass is the useful part of the kernel.

## 2. Frozen full-row lower bound

Let rho(w) be ANY frozen nonnegative residual row satisfying

 rho(w)>=c0>0                  for |w|<=1,
 |rho^e(w)|<=C0,
 |rho^o(w)|<=C0|w|             for |w|<=1,
 int_(|w|>1)rho(w)|w|^(-d-sigma)dw<=C0.                (LKB5)

Define its full output translation generator by the genuine
symmetric-PV convention

 T_(rho,tau) f(y)
    =PV int rho(w)[f(y-tau w)-f(y)]|w|^(-d-sigma)dw.

There are structural C1,C2, independent of A, such that

 T_(rho,tau) H(y)
       >=-C1 H(y)
         -[C2 A^(-sigma)/(tau Z)] Gamma_a(y).            (LKB6)

### Proof

Put r=|y| and s=a max r. Split small physical marks at
q=min(1,s/(8tau)). On |w|<=q, pair the even part and use
the first difference for the odd part. LKB3 and local comparison give

 local contribution
 >=-C H(y)[(tau/s)^2 q^(2-sigma)
                         +(tau/s)q^(2-sigma)].

If s<=8tau this is bounded below by
-C H(y)[1+(tau/s)^sigma]; if s>=8tau it is bounded below
by -C H(y). The estimate uses the real odd row; no drift is deleted.

On q<|w|<=1 retain all nonnegative receiving values and bound only
the outgoing loss. The latter is at most
C H(y)[1+(tau/s)^sigma]. The full |w|>1 outgoing loss costs
C H(y) by LKB5, and its receiving part stays nonnegative.
Thus one has the preliminary bound

 T H(y)>=-C H(y)[1+(tau/s)^sigma]
                  + selected nonlocal incoming gain.             (LKB7)

If r>=tau/2 then s>=tau/2 and LKB7 already gives T H>=-C H.

Suppose next r<=tau/2 and r>=R a for a structural R>=8.
Select the actual incoming marks with |y-tau w|<r/4.
They are outside the preceding local ball, satisfy
3r/(4tau)<|w|<5r/(4tau)<=5/8, and have rho>=c0.
Their contribution is at least

 c tau^sigma r^(-d-sigma)
                  int_(|z|<r/4)H(z)dz
 >=[c tau^sigma/(Z r^(d+sigma))][log(r/a)-C].           (LKB8)

Here r<=tau/2<=b, so LKB2 also gives
H(y)(tau/r)^sigma<=C tau^sigma/(Z r^(d+sigma)).
Choose R=R_* large enough that the logarithm in LKB8 dominates
the entire small-mark/outgoing negative term in LKB7.
R_* can depend on the ellipticity constants; it is independent
of A,tau,Z. Thus T H>=-C H outside r<R_*a.

Finally, if r<R_*a, LKB2 gives H<=C a^(-d)/Z and
Gamma_a(y)>=c_(R_*)a^(-d). Since s>=a,

 H(y)(tau/s)^sigma
    <=[C/Z](tau/a)^sigma Gamma_a(y)
    =[C A^(-sigma)/(tau Z)]Gamma_a(y).

This proves LKB6. If the annulus R_*a<=r<=tau/2 is empty,
the same core estimate covers it; no extra smallness condition
on tau or A is needed. All complete large marks remain in C1 H.

The key point is ONE-SIDEDNESS. The full absolute generator of H
need not have this endpoint bound. The positive incoming mass
in LKB8 is essential and is kept before taking the lower estimate.

## 3. The unchanged tempered copy preserves the bound

Let k_tau be the exact TBC density and define

 K=H*k_tau,    K_lo=Gamma_a*k_tau,    K_hi=Gamma_b*k_tau.

For every frozen row in LKB5, translation invariance in the OUTPUT
variable gives

 T_rho K=(T_rho H)*k_tau
      >=-C1 K-[C2 A^(-sigma)/(tau Z)]K_lo.               (LKB9)

This convolution does not require improved far-field derivative
estimates for k_tau. The paired small generator is in L1 because
H has finite first/second derivative norms; the complete large
rate is finite. Fubini is therefore justified before convolution.
TBC's positivity and probability mass preserve the inequality.

## 4. Application to the actual ordinary parent and all physical marks

Use the SAME NLA/GSR ordinary tagged cohort mu_c, original birth S,
immutable I, and full natural row

 Q(t,x,v,w)=q(t,x,v,w)g(v+w)/g(v).

At c=L-tau, use the scalar observation with unrevealed logarithmic
additive source scale:

 O=X_c+tau V_c+Y_(tau,A)+W_tau,
 Law(Y_(tau,A))=H_(tau,A).

Equivalently, this is the instantaneous phase mixture
Z^(-1)int_0^Z K_(A tau_*^(1/sigma)e^(-r/sigma))^*mu_c dr
followed by the unchanged TBC observation.
The auxiliary scale is NOT exposed.

Let P_i be its colored output densities, u=P_1/P, and
R=int P u(1-u). Define the SAME-predictor endpoint losses

 L_lo=sum_i int mu_i(dx,dv,ds) int
           K_lo(y-x-tau v)(i-u(s,y))^2dy,
 L_hi=sum_i int mu_i(dx,dv,ds) int
           K_hi(y-x-tau v)(i-u(s,y))^2dy.               (LKB10)

They are not the Bayes risks of separately refitted endpoint laws.

Choose the TBC coefficient A0 and a further fixed c1>0 below the
global tempered lower row, so that

 rho_(t,x,v)(w)=Q(t,x,v,w)-(A0+c1)ell(w)>=0,
 ell(w)=<w>^(-m).

This residual satisfies LKB5 uniformly in the actual parent phase:
its even/odd small bounds are GSR/TBC's, its small lower bound
is structural, and its full large rate is bounded.
The entire physical-minus-copy current is therefore

 C_phys=-sum_i E_mu int (i-u(y))^2
                         T_rho K(y-X-tau V)dy
           -c1 D_common,

 D_common=int P(y) int ell(w)|u(y+tau w)-u(y)|^2
                                      nu_Levy(dw)dy ds.           (LKB11)

This is the exact combined current. In particular the frozen row
is the ORDINARY PARENT row Q(t,X,V,w). No receiving row at V+Y/tau
has been substituted, and a structural common negative defect remains.

Because the squared loss is nonnegative, LKB9 yields the signed bound

 C_phys <=C1 R+[C2 A^(-sigma)/(tau Z)]L_lo
                         -c1 D_common.                 (LKB12)

This pays the full heterogeneous physical current using a LOWEST-scale
loss, with a coefficient tending to zero as A increases. It is stronger
than C R/tau, and it does not assume a row derivative or any conditional
independence between I and q.

## 5. Exact moving-scale current: the upper boundary survives

The two spatial endpoints satisfy b'/b=1/tau,
a'/a=(1+1/sigma)/tau, and Z'=-1/tau. Direct differentiation of
LKB1 gives the exact L1 identity

 dH/dtau=[H+sigma Gamma_b-(sigma+1)Gamma_a]/(tau Z).       (LKB13)

The derivative of k_tau is exactly the TBC copy generator, already
included in C_phys. Parent transport cancels V before expectation.
Consequently the full scalar current is

 R'=C_phys+[R+sigma L_hi-(sigma+1)L_lo]/(tau Z).          (LKB14)

Combining LKB12 and LKB14 gives

 R' <=[C1+1/(tau Z)]R
       +[sigma/(tau Z)]L_hi
       -[(sigma+1-C2 A^(-sigma))/(tau Z)]L_lo
       -c1 D_common.                                   (LKB15)

Choose A structurally large enough that C2 A^(-sigma)<(sigma+1)/2.
Then the complete lower boundary and a common physical defect remain
strictly favorable. The ONE positive term still outside the
coefficient-one comparison is

                     sigma L_hi/(tau Z).               (LKB16)

It is the genuine upper dilation boundary. The result does NOT
drop it, refit its predictor, or assert that it is O(alpha).

All identities are initially at fixed positive floors and fixed
classical stages. TBC scores, the L1 kernel derivatives, and the full
row bounds justify the paired-PV and Brier envelope passages.
Every scale and A are fixed before the native classical/exit limit.

## 6. Native faces and the exact remaining task

For fixed structural A, every velocity source scale is at most
A tau_*^(1/sigma). A small positive beta moment of the observation
displacement is therefore <=C_A tau^beta, uniformly in the hidden
scale. The SAME ordinary decoder theta_alpha and its unchanged
linear integrated fidelity give LFB's fixed-prior layer cake.
Thus this instantaneous unrevealed family has an integrated fine
Brier budget bounded uniformly in alpha; z0 may be increased by a
fixed constant depending on A. This argument uses only the
ordinary native law, not a new current-family fidelity assertion.

At c=0 the extra noise is independent of I and the original product
birth. Adding it to the existing positive coarse observation cannot
reduce Brier risk. Hence the ordinary positive coarse floor remains.

The new current bound LKB15 has a compatible coefficient-one
normalization and favorable lower endpoint. However L_hi is a loss
under the CURRENT mixture predictor. Its separately refitted Bayes
risk is smaller, not an upper bound. Even a fine budget for that
separate endpoint risk would not automatically pay LKB16 after
coefficient-one amplification.

The next concrete mathematical question is whether native chronology,
a paid receiving-field identity, or a further signed scale potential
controls LKB16 together with the retained lower loss and common defect.
Without that step LKB15 is not a proof of the target.

For clarity, moving the UPPER spatial endpoint to a fixed width
would remove LKB16, but would change the fine observation family.
The existing shrinking-noise fine proof would then not apply.
No such replacement is made here.

## Exact sources

- TBC f23d3bc7796fb18dc49b423d1a43ad40fd456cfc.
- GSR 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4.
- NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9.
- SAC v1 8cb7aba2f85ab5f2476d59afb802e22eeabde1df.
- LFB v2 c70dd6a3dca90da8b3718f11048982872a779bbe.
- RMC v1 762bf747fe17cc3616d92d77489f8cb7b2b9f32b and audit
  51fa281c733e0d6c85c4278628f305076313fd9e only for the distinction
  between actual recent and instantaneous source currents.

This note is an independent instantaneous-source derivation.
It does not assert that RMC's per-column comparison automatically
transfers an UNREVEALED mixture of many recent source ages.
The original target remains unresolved.

Version record: v1 fd12a1d952f35f9d1a4628aef5cf2f5f99ad93cf used
plus translations in the definition of the density generator. Version 2
uses the required minus translations for the unchanged actual row;
the lower-bound proof is invariant under this reflection. No estimate
or mathematical scope is changed.
