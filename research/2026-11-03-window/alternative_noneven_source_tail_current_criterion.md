# The fixed-source current-transfer criterion does not require even marks

Date: 2026-11-03. Author: `/root/alternative_mechanism`.
Status: complete auxiliary candidate; independent audit requested.
This extends STT's universal fixed-copy transfer criterion to genuine
source channels that are not even. The physical full row remains even.
The unrestricted Holder problem and the favorable copy-current sign
are not resolved.

## NST1. Exact scope and statement

Use CST's original conservative pure-jump kinetic law, bounded initial
velocity, immutable initial binary label, zero symmetric-truncation
drift, and increment-even stable upper bound of order 0<sigma<2.
Let lambda0 dt Gamma(dw) be one genuine finite marked channel, with
constant probability law Gamma and positive constant rate lambda0.
No evenness of Gamma is assumed. Its density is dominated by
C_Gamma |w|^(-d-sigma), as follows from its being part of a full stable
upper row. Keep its true source POSTvelocity and future.

Let T_eta be the equilibrium-seeded linear age from CST, and use the
same independent stable spatial copy and its complete four-face
current identity. Fix a positive-copy rectangle. Then

    W_(eta,w)-lambda0 W_w ->0

for EVERY admitted original law and immutable label if and only if

    r Gamma{|W|>r} ->0 as r->infinity.                (NST1)

Sufficiency is in every dimension. Failure is witnessed already by the
scalar additive two-anchor calibration used by STT. This is a criterion
for source-age CURRENT TRANSFER, not for Holder regularity. A source
with nonzero mean is not a change of the physical drift: it is a marking
inside the unchanged even full row.

The new point is that a common small translation leaves binary
information unchanged. Direct joint L1 comparison would incorrectly
charge a first-order source mean after division by eta.

## NST2. Ballistic source kernel and compensated centering

Let S have the mean-one exponential law, independent of W~Gamma, and
put

    A_eta=E min(eta^2 S^2 |W|^2,1).

The radial layer-cake proof of STT uses no symmetry, and gives

    A_eta/eta ->0  iff  (NST1).                      (NST2)

At physical time t, let J_(eta,t) be the probability kernel with atom
e^(-t/eta) at zero and remaining law

    integral_0^t eta^(-1)e^(-u/eta) Gamma_u du,

where Gamma_u is the law of uW. The genuine cohort proof from CST/SFE
compares actual and ordinary futures with the SAME PREhistory. It gives,
for each positive spatial copy scale ell,

 sum_i ||P_i-lambda0(p_i*J_(eta,t))||_1
           <=C lambda0 eta^(1+sigma)ell^(-sigma).  (NST3)

There is no source moment in this estimate: focal generator cancellation
is uniform in the actual incoming and source POSTvelocity, and convolution
with Gamma_u has L1 norm one. The original immutable I is retained.

At a fixed copy scale let Y have law J_(eta,t), and set

    b_(eta,t)=E[Y 1_(|Y|<=ell)],
    A_(eta,t,ell)=E min(|Y/ell|^2,1).

Uniformly in t, A_(eta,t,ell)<=C_ell A_eta and
|b_(eta,t)|^2/ell^2<=A_(eta,t,ell). Taylor expansion, compensated ONLY
on |Y|<=ell, gives

 ||g_ell*J_(eta,t)-g_ell+b_(eta,t).grad g_ell||_1
       <=C A_(eta,t,ell).                           (NST4)

The small-shift remainder uses the second derivative L1 norm; the
large-shift part is bounded by twice its probability. Taylor expansion
of the COMMON translation g_ell(. - b_(eta,t)) then yields

 ||g_ell*J_(eta,t)-g_ell(. - b_(eta,t))||_1
       <=C A_(eta,t,ell).                           (NST5)

Convolve each immutable colored prior with this identity. A common
translation preserves int q^2/p exactly. Stable-copy relative gradient
bounds also give |grad(q/p)|<=C/ell and comparable translated masses
when |b_(eta,t)|/ell is small. Comparing the actual population first to
the translated original one, then refitting to the original posterior,
proves

    |d_eta|+lambda0 R_eta
       <=C_ell lambda0[A_eta+eta^(1+sigma)].        (NST6)

The posterior square caused by the common translation is O(|b|^2/ell^2),
already paid by A_eta. The joint-variation error in (NST3)--(NST5) pays
the remaining refit as in CST17. No first-moment assumption is used.

## NST3. Sufficiency with the complete actual current ledger

The source's possibly heavy marks have every moment of order beta<sigma.
Choose the same beta as weighted LVM, max(0,sigma-1)<beta<sigma/2.
Its source product formula retains eta^(-1)psi_beta(V_POST)dN_source;
that term is integrable by the Gamma beta moment and the original
prevelocity moment. Evenness is used for the FULL physical row, not
for the separately marked source. Thus the genuine spatial-cutoff
currents exist in precisely the same order as CST/HSA.

The affine spatial source is unchanged because X and I do not jump.
Consequently, for the complete four-face functional B_w,

    W_(eta,w)-lambda0 W_w
       =B_w(d_eta)+eta^(-1)int w d_eta
                      +lambda0 eta^(-1)int w R_eta. (NST7)

The equilibrium seed makes the initial physical-time face exactly zero.
The other three faces obey (NST6), uniformly on the fixed positive-copy
rectangle. Hence

 |W_(eta,w)-lambda0 W_w|
       <=C lambda0[A_eta/eta+eta^sigma+A_eta].       (NST8)

By (NST2), this proves sufficiency of (NST1) without source evenness.
No uniform statement down to zero copy width is asserted here.

## NST4. Exact scalar calibration and the non-even refit term

For necessity use one constant isotropic stable physical row in dimension
one, with the two initial spatial anchors and immutable colors of STT,
and zero initial velocity. Choose the row amplitude large enough to
contain the fixed channel lambda0 Gamma. On the compact physical/copy
rectangle its original colored observed densities are

    p_0(x)=g_a(x+c)/2,   p_1(x)=g_a(x-c)/2, c>0,

where the stable scale a remains in one fixed positive compact interval.
Set p=p_0+p_1, b=p_1/p. The genuine Poisson-source Palm identity is exact
for this additive law:

    P_i/lambda0=p_i*J_(eta,t).                       (NST9)

It remains true for a non-even channel. One can decompose the additive
law into that finite channel and its independent residual including
the appropriate deterministic compensation drift; adding a single
channel mark shifts terminal position by uW. The full original law is
the same symmetric stable law throughout.

STT's two-anchor calculation, which concerns p,b only, gives uniformly
over the compact scale interval

    D(z)=int p(x)[b(x+z)-b(x)]^2 dx
              comparable to min(z^2,1).            (NST10)

Its proof uses strict stable unimodality, the positive local derivative
energy at z=0, compactness away from zero, and the nonzero limiting
debit as |z| tends to infinity. This part never required Gamma even.

Write tilde p_i=p_i*J, tilde p=tilde p_0+tilde p_1 and B=tilde p_1/tilde p.
First variation of the quadratic perspective gives the exact identity

    E_tilde-E =-D_J+int tilde p(B-b)^2,
    D_J=int D(z)J(dz).                              (NST11)

For one shift z, the linearized term is
int p[2b(x+z)b(x)-b(x+z)^2-b(x)^2]=-D(z), so this formula is valid for
ANY probability kernel J. The final term is the exact perspective
remainder, with its correct new-density denominator.

Unlike the even case, the first-order common mean can contribute to
both this refit and CST's additional old-density refit. It must not
be discarded.

## NST5. Compensated relative remainder controls that contribution

In this calibration use the fixed truncation |z|<=1 and define
b_(eta,t)=E[Y 1_(|Y|<=1)]. For one lag u the compensated convolution
remainder obeys, for i=0,1,

    r_(u,i)=p_i*Gamma_u-p_i+b_u partial_x p_i,
    |r_(u,i)(x)|<=C u^sigma p_i(x),
    ||r_(u,i)||_1<=C E min(u^2|W|^2,1).             (NST12)

The rescaled mark density is bounded by C u^sigma |z|^(-1-sigma).
On |z|<=1, relative second-derivative bounds for the stable density,
with bounded-shift comparability, pay the compensated remainder by
C z^2 p_i(x). On |z|>1 use the elementary stable-tail convolution
bound

 int_(|z|>1) (1+|x-z|)^(-1-sigma)|z|^(-1-sigma)dz
                         <=C(1+|x|)^(-1-sigma).

It follows by splitting at |z|>=|x|/2 or |x-z|>=|x|/2; small bounded
x is immediate. This proves the relative estimate in (NST12), with
the uniform stable-scale and anchor translations retained. The L1
estimate is the compensated Taylor bound (NST4).

After averaging the ages, the remainders have relative bound
C eta^sigma p_i and L1 bound C A_eta. Also b_(eta,t)->0 uniformly in t.
Thus tilde p/p tends uniformly to one. The posterior numerator error is

    (tilde p_1-p_1)-b(tilde p-p)
       =-b_(eta,t) p partial_x b+r_1-b(r_0+r_1).

The last remainder has relative bound C eta^sigma p and L1 bound
C A_eta. Squaring and using tilde p>=p/2 therefore gives

 int (tilde p+p)(B-b)^2
       <=C[|b_(eta,t)|^2+eta^sigma A_eta].           (NST13)

This is the exact replacement for the stronger even-source refit
bound. No uncentered first moment is estimated by A_eta alone.

## NST6. Failure of the tail criterion forces a nonvanishing defect

If (NST1) fails, (NST2) supplies a sequence eta_n->0 and c1>0 with
A_(eta_n)>=c1 eta_n. For every fixed L, splitting W at L and using
Cauchy--Schwarz on its tail gives, uniformly in t,

    |b_(eta,t)|^2
       <=2 eta^2 L^2+2 Gamma{|W|>L} A_eta.

Along this sequence divide by A_eta, first let eta tend to zero and
then L tend to infinity. Hence

    sup_t |b_(eta,t)|^2=o(A_eta).                    (NST14)

Equations (NST13)--(NST14) make BOTH refit terms o(A_eta). By (NST10),
D_J is bounded below by c A_eta uniformly on every positive physical-
time substrip. Truncating the exponential lag at t loses at most
e^(-t/eta), which is negligible: a nontrivial fixed Gamma gives
A_eta>=c_Gamma eta^2. Globally D_J<=C A_eta. The four faces in (NST7)
are O(A_eta), whereas the reaction is divided by eta. Combining the
exact (NST11) with (NST7) therefore yields on this subsequence

    lambda0 W_w-W_(eta,w)
         >=c lambda0 A_eta/eta,
    |lambda0 W_w-W_(eta,w)|
         <=C lambda0 A_eta/eta                     (NST15)

for all sufficiently small terms of the sequence. In particular
universal transfer fails. This proves necessity and completes (NST1).

The lower comparison is asserted on a tail-failure subsequence. The
even theorem's comparison for ALL sufficiently small eta is not being
copied without justification. For example, a deterministic mark has
a leading common drift whose mean-square refit cancels the leading
uncentered second-moment debit; a Dirac mark is only a diagnostic here,
since it is not a genuine density subchannel. Narrow smooth sources
show why the mean correction must remain in a general expansion.

## Sources and remaining conclusion

- STT: `root_sharp_source_tail_current_transfer_criterion.md`,
  `34346b4d80a03224996ecd5e4827865aa3540617`, independently audited in
  `alternative_audit_sharp_source_tail_transfer.md`,
  `66488afbc8ae99c5b030b97a0093564c10e70390`.
- CST: `alternative_centered_source_age_spatial_current_transfer.md`,
  `884c5052649665bcac71244547ff76267aeabbb1`.
- SFE: `alternative_signed_fractional_source_age_current.md`,
  `6bfbe0aa1e39929c97734233957dd037f3a72a4e`.
- HSA: `alternative_heavy_source_current_anomaly.md`,
  `5499314ecec49b676bad986455ff3de0764fca42`.

The cancellation prices a fixed non-even source's common spatial drift.
It does not give an upper sign for original EWR copy heat or permit an
unpriced state-/copy-dependent change of source law.
