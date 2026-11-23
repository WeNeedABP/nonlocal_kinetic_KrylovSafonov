# QHR36 — A small actual reserve with a quadratic height exponent

21 November 2026. Author: `/root/height_particles`.
**Auxiliary original-law estimate; independent audit requested.**
The quadratic-exponential weight and its receiving conjugate are already
QHC30, not a new idea here. The new calculation combines that weight
with HCA36's actual square-root reserve. It separates a small total live
cross budget from superpolynomial native fine decay for sufficiently
thin observation tails. The full Gaussian kinetic clock is not proved.

## 1. Same actual height, two parameters, and exact convexity

Use one genuine HSP35 v2 cohort on [s,T], with original mass m and

    H>=0,   E H_s<infinity,
    E[H_tau|F_eta]<=H_eta+A E[tau-eta|F_eta],
    B_H=E H_s+A m(T-s).                              (Q1)

The physical path, its full even stable row, its true joint receiving
heights, and its singular vertical activity are unchanged. Expectations
include the cohort mass. Take parameters

    epsilon>0,       0<delta<=1,
    Q(h)=2epsilon h+delta epsilon^2 h^2,
    g(h)=exp[-Q(h)],        ell(h)=sqrt(g(h)),
    z=epsilon h,    b(h)=-g'(h)/g(h)=2epsilon(1+delta z).
                                                               (Q2)

Direct differentiation gives

    g''=2epsilon^2[2(1+delta z)^2-delta]g>=0,
    ell''=epsilon^2[(1+delta z)^2-delta]ell>=0.      (Q3)

Thus BOTH g and its square root are convex decreasing on the entire
true receiving domain h>=0. Since g' is increasing,

    0<=-g'(h)<=2epsilon,
    0<=1-g(h)<=2epsilon h.                          (Q4)

The exact slope/log-weight relation is

    b(h)=2epsilon sqrt(1+delta Q(h)).               (Q5)

For a true receiving height h'>=0 define the convexity debit

    D_g(h,h')=g(h')-g(h)-g'(h)(h'-h).

The identity

    D_g=(ell(h')-ell(h))^2
        +2ell(h)[ell(h')-ell(h)-ell'(h)(h'-h)]

and convexity of ell prove

    D_g(h,h')>=(ell(h')-ell(h))^2.                  (Q6)

For a continuous vertical quadratic variation the same fact reads
g''/2=(ell')^2+ell ell''>=(ell')^2. No pairing of different receiving
heights or cancellation of their separate factors is being used.

## 2. The entire positive actual reserve is small

The actual convex chain calculation has the weak form

    dg=local martingale-A b(H)g(H)dt+dR_g,
    dR_g>=0.                                        (Q7)

The reserve contains the true jump convexity debit, the continuous
vertical contribution, the excess from an original height drift below
A, and the favorable singular activity. Its expected total satisfies

    E R_g([s,T])
       <= E[1-g(H_s)]+A E integral_s^T b(H_t)g(H_t)dt
       <=2epsilon B_H.                              (Q8)

Consequently

    E sum_(s<t<=T, physical jumps)
          [ell(H_t)-ell(H_(t-))]^2<=2epsilon B_H.     (Q9)

This is the useful small parameter. It is independent of delta in
(0,1], and requires the ORIGINAL height first moment in Q1.

For the HSP realization, apply the argument first to its bounded
coordinates H_R=RH/(R+H). Their ordinary drift is at most A; their
singular drift is nonpositive and has no physical action. The convex
decreasing functions g(H_R) and ell(H_R) have the signs Q3 and Q7 at
every admissible state/control, even when the singular measure is not
carried by the current particle state. The functions g(H_R), ell(H_R),
and -g'(H_R) converge uniformly on H>=0 to their displayed finite-height
versions. A compact-height restriction followed by the uniformly
vanishing tails proves that assertion. Nonnegative remainders pass by
Fatou; source terms pass by bounded convergence. This gives Q8--9
without claiming finite-stage height uniform integrability or an
instantaneous pre-relaxation receiving first moment.

The same elementary estimate also preserves coarse weighted mass:

    E[1-g(H_t)]<=2epsilon E H_t<=2epsilon B_H.       (Q10)

For any fixed positive observation kernel, Brier overlap is increasing
in each color mass and has first variations in [0,1]. Thus if D_0 is
the unweighted overlap and D_g the overlap of the ACTUAL g-weighted
populations, then

    0<=D_0-D_g<=2epsilon B_H.                       (Q11)

At a fixed coarse observation, a positive D_0 is therefore preserved
by sufficiently small epsilon. There is no dependence on a fine
observation floor in Q11.

## 3. HCA's full original cross uses the same small reserve

For every frozen physical test B in [0,1], the algebraic identity

    delta g=2ell delta ell+(delta ell)^2

and Cauchy--Schwarz give exactly HCA's sender-energy estimate. For the
same Brier posterior beta_i=(p_(1-i)/p)^2 under the g-weighted SENDING
population, Jensen and the original k<=Lambda give

    E_w<=4Lambda Dcal_w,
    |Cross_w|<=eta Dcal_w+(1+4Lambda/eta)H_w.        (Q12)

Here H_w is the actual weighted square-root jump activity from Q9,
and Dcal_w is HCA's original-row posterior jump square. The cross has
the full original physical row k, not k g'/g and not a copy-subtracted
row. The same proof works before output/mark cancellation by using
the source-output-mark product measure.

With an independent copy-age h in (0,H_*] and 0<=beta<1,

    H_(h^(-beta))
       <=[H_*^(1-beta)/(1-beta)]2epsilon B_H.        (Q13)

An averaged terminal anchor has the same bound. A SINGLE prescribed
terminal diagonal retains its actual weighted activity; Q13 gives no
bound for it. In particular this note does not silently permit beta>=1.

## 4. The true height source is a sublinear logarithmic risk clock

Let K be the same probability observation kernel for both colors.
Set w_i=g(H) beta_i on the actual source/output base measure; its total
unweighted mass is m. Euler homogeneity gives

    sum_i integral w_i =D_g,
    0<=w_i<=g(H)<=1.

Since Q(H)=log(1/g(H))<=log(1/w_i), Q5 and Jensen give

    S_g:=A sum_i integral b(H)g(H)beta_i
       <=2epsilon A D_g sqrt(1+delta log(m/D_g)).    (Q14)

The zero-risk case is understood by continuity. For a direct concavity
check, f(w)=w sqrt(1+delta log(1/w)) satisfies

    f''(w)=-delta/[2w sqrt(L)]
            -delta^2/[4w L^(3/2)]<=0,
    L=1+delta log(1/w),       0<w<=1.

Thus the source in the exact live Brier balance is -S_g, with Q14
as its actual bound. It is NOT the constant-slope source
-theta A D_g of a linear exponential.

For comparison, if a separate complete clock gave along a genuine
decreasing-age characteristic

    D_g'>=-(C/h)D_g-S_g

with all other terms paid, then L=log(m/D_g) would satisfy

    L'<=C/h+2epsilon A sqrt(1+delta L).              (Q15)

The last term is a physical-time sublinear logarithmic clock. For
example sqrt(1+delta L)<=1+sqrt(delta)sqrt(L), followed by Young or an
integrating factor, gives a finite power lower floor at h down to zero
on a finite strip. No complete inequality of this type is asserted
by Q12 alone: an additive absorbed activity remains unless its actual
diagonal/source-age comparison is separately paid.

## 5. Native fine decay is superpolynomial for thin enough noise

Assume on the entire classified carrier the actual native own-height
comparison gives a same-time observed-metric separation

    dist(K_0(M),K_1(M))>=c exp(-C M).                (Q16)

Assume the independent observation at width e has the corresponding
uniform tail bound

    P{noise distance>r}<=C_1 exp[-c_1(r/e)^a],
    a>0.                                            (Q17)

This covers a correctly scaled Gaussian/super-Gaussian phase observer
in its declared metric. It is an explicit observer assumption, not
a conclusion about the stable SFC kernel.

Choose a fixed kappa>0 with C kappa<1, and set
M_e=kappa log(1/e). A nearest-low-height-set classifier gives

    D_g(e)<=m exp[-2epsilon M_e-delta epsilon^2 M_e^2]
       +C m exp[-c e^(-a(1-C kappa))].              (Q18)

Both terms are smaller than every fixed power of e. Hence for each
N<infinity and fixed epsilon,delta>0 there is a finite constant
C_(N,epsilon,delta) such that

    D_g(e)<=C_(N,epsilon,delta) m e^N.              (Q19)

The constant need not stay bounded as epsilon or delta decreases.
The first term follows solely from the ORIGINAL native height gap
and the quadratic exponent; its power is not tied to the small source
slope epsilon. The second term retains the actual observation noise.

For the standard stable SFC observer only a polynomial noise estimate
has been supplied. In that case its noise term still caps the available
fine power. Q19 must not be applied to it. A local native comparison
also leaves every outside-carrier error; it does not prove Q16 globally.

## 6. Recorded full-mark cost and the earlier conjugate obstruction

The fixed-rate large-mark recording calculation of HGR extends without
changing receivers. At an actual recorded mark the receiving optimized
loss and receiving height are nonnegative. After the FULL original
height source has been substituted, the possible debit is at most

    rate times sum_i integral g beta_i[1+b(H)H].

Here b(H)H=2z+2delta z^2<=2Q(H). The same Euler/Jensen calculation
therefore bounds this debit by

    rate D_g[1+2log(m/D_g)].                         (Q20)

For a fixed physical recording cutoff this is still a physical-time
logarithmic clock, with no inverse fine-scale factor inserted. If the
cutoff moves with observation width, its actual growing rate remains.

QHC30 already computes the exact receiving conjugate for
g(h)=exp(-a h-b h^2). In the present notation a=2epsilon and
b=delta epsilon^2. Its maximum convex-root exponent and its negative
interior score-curvature coefficient are

    q_max=2/delta,
    k(h)=delta/[2(1+delta epsilon h)^2-delta]
                         <=delta/(2-delta).          (Q21)

Thus delta controls that defect independently of the small-reserve
parameter epsilon. QHC's true affine receiving-height pair has zero
paired original HEIGHT curvature but a strictly negative paired score
cost. That calibration remains valid. Its Hellinger square is nonzero,
so Q8--13 supply a specific new possible payment; they do not make the
receiving conjugate linear or erase its defect pointwise.

## 7. Exact useful gain and remaining comparison

For fixed delta>0, one can first make epsilon small enough to preserve
a coarse overlap and make the actual integrated live-cross reserve
small, while the native fine weighted overlap still has every fixed
power for an observer satisfying Q17. This separates two parameters
that are tied together for a linear exponential.

To turn this gain into a contradiction, one still needs the SAME
observer's full passive kinetic clock with enough retained square to
absorb Q12, its physical-to-age/anchor comparison, and its actual
source/exit ledger. An age average may not be replaced by one diagonal,
and the old QHC score defect remains present. No such closing estimate
is proved here.

## Exact provenance

- QHC30, `research/2026-11-18-afternoon-continuation/notes/forecast_quadratic_exponential_height_receiving_conjugate.md`,
  blob `891b775225ae9baefb3890fc871068566fa76a0b`, read in full. The
  quadratic weight, convex roots, superpolynomial height tail, exact
  receiving conjugate, and affine-pair obstruction are inherited.
- HSP35 v2, `fe42198eb3ab21c7ab8715666a791b6ec58385e8`, with root
  audit `4b7feb677d0406be381122d05ae460d3480e22d3`.
- AEL35, `f21ee9266971d0be5ecd529f5aae61fdd25a1d48`, with matching
  audit `42f0811622f5d35818b1304e832305b324a876e9`, both read in full.
- HGR35, `809ad71fadd6f63fecc7e025d53e942746e2c86e`, with matching
  audit `386f921382e2c741ee3dbd3d8fa7c0cb1d1c6a56`, both read in full.
- HCA36, `../notes/current_exponential_hellinger_cross_absorption.md`,
  blob `884b35e112e123bba6aae47ea8edf5cbb479d22c`; independent audit
  `../audits/particle_audit_exponential_hellinger_cross_absorption.md`,
  blob `8737ab4152727601312a69dc9cdba5eaeb7fa4f1`.

