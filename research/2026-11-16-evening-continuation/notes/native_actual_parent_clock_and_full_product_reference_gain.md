# Actual parent oscillation clocks give a full-product reference gain

Date: 2026-11-16 UTC. Author: /root/native_information.
Identifier: **ACP26**, version 1.
Status: complete candidate; independent audit requested.
Dimension one. Positive Sobolev gain is asserted for 0<sigma<1.
The parent source follows its actual full-row law. The post-source
propagator in the theorem remains the CONSTANT kinetic stable reference.

TMP26 handles a transverse receiver slice along any bounded-speed path.
Here actual upper stable activity replaces that slice: on each kinetic
age cell, the parent velocity has only a controlled expected number of
oscillations at the intrinsic velocity scale. Receiver velocities near
the current parent velocity have small product mass. All other velocities
admit TMP's exact intercept transform on the corresponding stopping
intervals. The result keeps the FULL product receiver and every physical
mark, without a spatial Frostman premise or a parent velocity moment.

## 1. Actual parent and the exact reference map

Fix a finite time horizon H, 0<sigma<2 and a0>0. Let (X_s,V_s) be an
existing adapted parent process with X_s-X_t=int_t^s V_u du and cadlag V.
Its law need not be Markov. Assume it has the following upper-activity
decomposition on every deterministic time interval [A,B] and every
0<r<=1:

    V_t-V_A=M_t^r-M_A^r + A_t^r-A_A^r
                                +sum_(A<s<=t) Delta J_s^r,

    E([M^r]_B-[M^r]_A | F_A)<=C(B-A)r^(2-sigma),
    E N^r_(A,B) | F_A<=C(B-A)r^(-sigma),
    TV(A^r;[A,B])<=C(B-A)r^(2-sigma).                 (ACP1)

Here M^r is a square-integrable compensated small-jump martingale,
J^r contains the jumps larger than r/4, and N^r counts them.
The cutoff r/4 is part of this convention; constants absorb it.
The finite variation A^r is predictable. No size or moment bound
on the LARGE jumps is assumed.

Section 2 verifies ACP1 for the original even bounded stable row
and for the actual Student-ground natural row. Only their upper
bounds and exact canonical drift are used.

Let eta be ANY fixed bounded probability density on R, so eta is
also in L2. Let a(s,omega,v,w) be a measurable label, even in w,
with |a|<=M. It may retain the actual parent history. For the
estimate below it may even depend on the whole parent path:
the deterministic estimates are applied before path averaging.
Its dependence on the freshly selected velocity v is unrestricted.

Define the literal product collision forcing in weak form by

    C_s(dx,dv)=E_parent[
                   L_(a_(s,omega))^*
                        {delta_(X_s)(dx)eta(v)dv}],

and its constant-reference spatial projection by

    F(t)=proj_x int_0^t S_(t-s)^* C_s ds,
    0<t<H,                                              (ACP2)

where S_h has backward generator v partial_x+a0 L_0 and normalized
stable symbol -|zeta|^sigma. A bounded predictable source gate or
intensity is absorbed into a. A finite parent mass multiplies
the estimate below; no color or birth fiber is separately normalized.

For every spatial block N<=|k|<2N, N>=2,

    ||P_N F||_(L2((0,H) times R))
       <=C M sqrt(H)(||eta||_infinity+||eta||_2)
              N^[(sigma-1)/(2(1+sigma))]sqrt(log(eN)).
                                                           (ACP3)

The constant depends on the activity constants in ACP1, sigma,a0
and the fixed age partition. It contains no derivative norm, no
parent velocity cutoff, and no spatial Frostman constant.

Consequently for 0<sigma<1 and every

    0<=alpha<(1-sigma)/(2(1+sigma)),

F belongs to L2_t H_x^alpha, with the displayed structural coefficient
and its elementary low-frequency source bound. At sigma>=1,
only ACP3's explicit block estimate is asserted.

## 2. The upper-activity premise retains the full actual law

For the ORIGINAL process with even predictable row
0<=q_s(w)<=Lambda and Levy density |w|^(-1-sigma), split the velocity
at physical mark r/4. The small compensated part satisfies

    E([M^r]_B-[M^r]_A | F_A)
       =E int_A^B int_(|w|<=r/4) w^2 q_s(w)nu(dw)ds | F_A
       <=C(B-A)r^(2-sigma).

The complete count of marks |w|>r/4 has predictable intensity at
most C r^(-sigma). It has finite expected count even when its jump
sizes have infinite first moment. Evenness makes the annular
compensation drifts zero, so A^r=0. This proves ACP1 at every
0<sigma<2 for that existing original law.

For the NLA natural Student ground, the actual row is
Q_s(v,w)=q_s(v,w)g(v+w)/g(v), and its canonical drift is retained.
On |w|<=1 the ratio is bounded above uniformly and

    |Q_s(v,w)-Q_s(v,-w)|<=C |w|.

This follows from the original evenness and the bounded logarithmic
derivative of g. The complete large natural rate is uniformly bounded
by NLA12. Hence the same small bracket and large count bounds hold.

Splitting the EXACT natural canonical generator at r/4 leaves drift

    b_r(s,z)=symmetric-PV int_(|w|<=r/4) w Q_s(z,w)nu(dw),

with |b_r|<=C r^(2-sigma). Indeed its odd pairing is bounded by
C int_(|w|<=r/4) w^2 nu(dw). This is precisely the remainder after
subtracting the annular compensation from NLA10's canonical drift;
that drift is not set to zero. Its integral supplies A^r in ACP1.

Thus the actual natural parent law also meets ACP1, without suppressing
a physical tail or asserting increment evenness for Q itself.
The coefficient label in ACP2 is still an ORIGINAL-even label;
applying it to a natural-ground product commutator requires the
exact conjugation and terminal weight recorded later.

## 3. A quantitative count of actual velocity-oscillation intervals

On a deterministic interval [A,B] of length L, put tau_0=A and
successively stop when

    |V_t-V_(tau_j)|>=r,

or at B, whichever comes first. Let K_r be the number of resulting
nonempty intervals. On the interior of each interval,

    |V_s-V_(tau_j)|<=r.                              (ACP4)

Cadlag paths have finitely many oscillations of a fixed positive
size on a compact interval. One may alternatively stop the count
at n throughout the following estimates and then let n increase.

A completed r-exit interval containing a jump of J^r is charged to
one such actual large jump. Disjoint intervals use disjoint marks.
Among intervals with no such jump, those having drift variation
greater than r/2 are at most 2 TV(A^r)/r. On every remaining completed
exit interval,

    |M^r_(tau_(j+1))-M^r_(tau_j)|>=r/2.

Optional square-martingale isometry on the bounded stopping
partition gives

    E sum_j |M^r_(tau_(j+1))-M^r_(tau_j)|^2
                  <=E([M^r]_B-[M^r]_A).

This estimate may include the final incomplete interval; dropping
a nonnegative summand only improves it. The large-jump overshoot
is never squared and needs no moment.

Using ACP1 and r<=1 therefore yields, also conditionally at A,

    E K_r <=1+C L r^(-sigma)
                    +C L r^(1-sigma)
              <=1+C' L r^(-sigma).                  (ACP5)

This is an ACTUAL stopping-time count. No independent clock or
frozen future law has been substituted.

## 4. A deterministic far-cone transform on one source-time cell

Fix an age band b/2<=h<=2b. Partition the OUTPUT time interval
(0,H) into disjoint cells J of length at most b. For each cell
choose a deterministic source interval J' of length at most 3b
containing every s=t-h with t in J and h in this band; intersect
with [0,H]. For example, if J=[t_0,t_0+b], take
J'=[t_0-2b,t_0+b/2] intersect [0,H].

On each parent path, make the r-oscillation partition of J' from
Section 3. For a receiver variable u, split the source amplitude
on its j-th stopping interval into

    near: |u-V_(tau_j)|<=2r,
    far:  |u-V_(tau_j)|>2r.                          (ACP6)

For fixed u in the far portion, ACP4 gives
|u-V_s|>=r throughout that WHOLE stopping interval, with constant
sign. Hence s->a=X_s-su is strictly monotone there.
The same one-dimensional intercept change as TMP gives

    Tf(t,x)=int G(x-tu,u)du,

where G is the sum of the pushed-forward amplitudes from the
K_r intervals. At any (a,u) there are at most K_r summands.
Cauchy--Schwarz and the exact Jacobian therefore give

    ||G||_2^2
       <=K_r int_(J') ds int_far
                         |f(s,u)|^2/|u-V_s| du.           (ACP7)

If |f(s,u)|<=M eta(u-c), with ANY constant shift c, then

    int_far |f(s,u)|^2/|u-V_s|du
      <=C M^2[||eta||_infinity^2(1+log(1/r))
                                      +||eta||_2^2].     (ACP8)

For distances from V_s between r and 1 use the bounded density
and integrate du/|u-V_s|; outside that interval use L2.
The constants are independent of both the shift c and the
parent velocity. The source can carry an arbitrary bounded
time/velocity label.

The exact free averaging identity is

    int dt dk |k||T_hat_x(t,k)|^2=C||G||_2^2.

It is just Plancherel in t for
T_hat_x(t,k)=int exp(-iktu)Ghat_a(k,u)du.
Thus the far-cone map on the N block has pathwise bound

    C M N^(-1/2)
       sqrt(|J'| K_r)
       (||eta||_infinity+||eta||_2)
                                  sqrt(1+log(1/r)).      (ACP9)

No smoothness of V or of the stopping partition is needed.
At interval endpoints, one-dimensional Lebesgue source time
assigns zero mass, so no source atom has been discarded.

## 5. Exact age/reference multipliers and the near cone

Use a fixed smooth age partition chi(h/b). For the reference band,

    A_(k,b)(h)=chi(h/b)
       exp[-a0|k|^sigma h^(1+sigma)/(1+sigma)],
    D=N^sigma b^(1+sigma).

As proved directly in TMP7, its Fourier expansion in h/b has
coefficients obeying

    |beta_(k,b)(lambda)|
       <=C_L exp(-cD)(1+|lambda|)^(-L),    L>1.          (ACP10)

For each lambda the factor exp(i lambda(t-s)/b) multiplies
the output by exp(i lambda t/b) and the SOURCE by
exp(-i lambda s/b). That source is independent of k and has
the same norm in ACP7. The k-dependent beta remains a bounded
output multiplier. Minkowski in lambda proves ACP9 for the
reference age band, with the factor exp(-cD).

For the near cone, |f(s,u)|<=M eta(u-c)1_(|u-V_tau_j|<=2r),
so ||f(s,.)||_2^2<=4r M^2||eta||_infinity^2.
At each source time s,

    int_(b/2)^(2b) dh int_(N<=|k|<2N)
          |int exp(-ihku)f(s,u)du|^2 dk
                           <=C||f(s,.)||_2^2.           (ACP11)

Indeed set zeta=hk. At fixed zeta the remaining integral
in k of 1/|k| is at most a fixed multiple of log 2.
Velocity Plancherel finishes the proof. The spatial factor
exp(-ikX_s) has modulus one and does not change ACP11.

Cauchy--Schwarz in the age integral, followed by
(t,h)->(s=t-h,h), now bounds the near-cone reference map on
one output cell by

    C M b sqrt(r)||eta||_infinity exp(-cD).              (ACP12)

The same split is kept while h varies; it was defined on the
whole deterministic source cell J', not fitted to each output
time. This is why ACP11 is applicable.

## 6. Averaging the true parent and summing physical time cells

On one output cell, Minkowski in the parent law and Jensen give
E sqrt(K_r)<=sqrt(E K_r). ACP5 with |J'|<=3b therefore replaces
K_r in ACP9 by C(1+b r^(-sigma)). The near estimate is already
uniform pathwise.

The output cells are disjoint. Squaring and summing their norms
is legal even though their source intervals overlap; no source
orthogonality is claimed or needed. There are at most
C H/b cells for b<=2H, which is the only possible age range on
the target time strip. Thus the COMPLETE zeroth-order reference
map, with receiver envelope eta(u-c), obeys

    ||band||_2
      <=C M sqrt(H)(||eta||_infinity+||eta||_2) exp(-cD)
          {sqrt(b r)
            +N^(-1/2)
                sqrt[(1+b r^(-sigma))(1+log(1/r))]}.
                                                           (ACP13)

A shorter last output cell only improves its source-length bound.
If b is comparable to H, the same displayed estimate follows
with a structural constant from one cell.

Every estimate is uniform in the constant receiver shift c.
The actual upper activity controls only the parent stopping count;
it is not used as a fictitious independence of the future coefficient.

## 7. Full physical marks and the intrinsic clock

For each physical mark w, the source label is held fixed before
any averaging. On |w|<=1/(Nb), the centered multiplier
cos(hkw)-1 can be included in ACP10. Its scaled-age Fourier
coefficients acquire the factor C(Nb|w|)^2, exactly as in TMP:
the finitely many derivatives of cos(kbw r)-1 have that
quadratic bound when |kbw|<=2. The near estimate ACP12 has
the same factor by its pointwise bound.

For |w|>1/(Nb), write the cosine as the two receiver shifts
c=w,-w and the unshifted term. ACP13 is uniform in c, because
both the near receiver mass and the far logarithmic integral
use only the unchanged L-infinity and L2 norms of eta.
The entire receiving tail is included.

Minkowski in w therefore multiplies ACP13 by

    int_(|w|<=1/(Nb)) (Nb|w|)^2 nu_sigma(dw)
       +int_(|w|>1/(Nb)) nu_sigma(dw)
                            =C_sigma(Nb)^sigma.           (ACP14)

Now choose, for the WHOLE N block,

    b_N=N^(-sigma/(1+sigma)),
    r_N=(1/4)N^(-1/(1+sigma)).                          (ACP15)

In particular b_N r_N^(-sigma) is a fixed structural constant.
For b arbitrary, the braces in ACP13 are at most

    C N^(-1/2)[1+sqrt(b/b_N)]sqrt(log(eN)).             (ACP16)

The near term uses b_N r_N=C/N. The count term uses
b r_N^(-sigma)=C b/b_N.

After multiplying by ACP14, sum dyadic b around b_N. The
remaining dimensionless series is

    sum_j 2^(j sigma)[1+2^(j/2)]
                         exp[-c 2^(j(1+sigma))],

which converges at both ends because sigma>0. Its prefactor is

    N^(-1/2)(N b_N)^sigma sqrt(log(eN))
       =N^[(sigma-1)/(2(1+sigma))]sqrt(log(eN)).

This proves ACP3. The physical-time cell overlaps have already
been paid in ACP13; no further cross-term cancellation is used.

## 8. Cutoffs, source normalization and exact native scope

First prove the formulas at finite physical mark annulus.
For every t,k, the complete paired Fourier integral at a fixed
parent path is dominated after mark integration by
C M |k|^sigma int_0^t (t-s)^sigma ds. Averaging parent paths
preserves this bound. Thus the full Fourier map exists and
finite annuli converge to it. The preceding estimates are uniform,
so Fatou retains ACP3. The strict dyadic square sum gives the
positive Sobolev range. Low frequencies on (0,H) have their
elementary bound from the same Fourier domination.

A genuine product reset has source
E[alpha_s delta_(X_s)] tensor eta, with a bounded predictable
intensity alpha_s and any retained actual sender gate. These
factors can be included in a. A color restriction is another
bounded gate, and a fixed total cohort mass simply multiplies
the estimate. No tiny conditional source mass is divided out.

The original parent or NLA natural parent can satisfy ACP1 while
its spatial marginal is singular or has no known density.
The theorem therefore uses actual product-source chronology
beyond a frozen prior. It does NOT assert that the FULL evolved
phase measure is a product.

In particular ACP2 propagates the product collision forcing
through S_h. Replacing S_h by the actual variable-row future
would require a new argument. Its Duhamel expansion retains
nonproduct forcing from the actual old prior, exactly as in
DPF/WPG and HVR. A natural-ground use also retains its terminal
ground weight and exact conjugated potential; an unweighted
reference estimate alone is not that weighted estimate.

No native source-minus-square, true-anchor prior defect,
actual spatial overlap, or target Holder estimate is claimed.

## Exact sources and provenance

- TMP26 v1, 1e5f008552530f6893d7d926748dd72a24273c0e:
  the exact intercept averaging identity and scaled-age Fourier
  multiplier argument. ACP replaces its globally transverse
  slice by actual stopping intervals plus a small near cone.
- FTC26 v1, 55552e80bb7e33cc20fcac8e8f017e2ef4c95a37:
  fixed-carrier time-frequency gain and full-mark bookkeeping;
  independent Fourier audit 5076019cbd7c5ad7ba2a54e0ba35f7dad50b5734.
- DPF26 v1, 1edf8332b697796585f76f4aadda2016e786e186:
  same constant kinetic reference and exact product-forcing scope.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9,
  NLA7, NLA10--12: actual natural prefix, canonical drift,
  bounded small row and complete finite large rate.
- BPO, 384988fe8e6ae5c421d1a614f4f1ebe8cb73b982:
  existing genuine product-source/time geometry. Its unpaid
  actual-future spatial debit remains distinct.
- HVR v1, 39f5d7e13dbbb32466bbae912a7c1c5a05834c14:
  actual product-reset commutator and old-prior remainder.

Root suggested pursuing the genuine moving-parent extension.
The new quantitative step is the actual oscillation count ACP5,
localized to each physical age cell before the far/near averaging.
Its scale b r^(-sigma) of order one yields ACP3 without a
spatial Frostman input. Independent review is required.
