# Averaged Borel phase-row realization, with the exact Markov distinction

Date: 2026-11-02. Author: /root/rank_source.
Status: a feedback martingale realization in the bounded-jump auxiliary
class, using the precise superposition theorem below. This does NOT
construct a phase-Markov or Borel-right family and does not resolve the
saved Hölder target. In particular it does not pay MAC's premise (M).

## ABR1. Scope and conclusion

Let Z=(X,V) be the actual scalar auxiliary law on [0,T], with
X_t=X_0+integral_0^t V_s ds, a pure-jump velocity martingale, no continuous
martingale part, and zero symmetric-truncation drift. Its predictable
jump compensator is

                 k_t(w) nu(dw) dt,                         (ABR1)

where nu(dw)=c_sigma |w|^(-1-sigma)dw, 0<sigma<2, the row is increment
even, vanishes for |w|>=M, obeys 0<=k_t(w)<=Lambda, and has the global
small-mark floor k_t(w)>=lambda for 0<|w|<M0, where 0<M0<=M.
Changing harmless endpoint conventions at M has no effect. Assume

                 E[|X_0|+|V_0|^6]<infinity.                (ABR2)

The same argument works with other uniform moment envelopes; ABR2 is
chosen to retain the H6 scope used by AES/PPA/WCP. Let mu_t=Law(Z_t).
Suppose, when the graph assertion is needed, that for one Borel u,

        V_t=u(t,X_t) for dt dP-almost every (t,omega).      (ABR3)

There exists a NEW actual cadlag phase law with the SAME mu_t at every
deterministic time, whose velocity jump row is the Borel conditional
barycenter

        bar k(t,z,w)=E[k_t(w) | (t,Z_t)= (t,z)]            (ABR4)

in the occupation-measure sense specified below. It has the same
kinematic identity, bounded jumps, even lower/upper row bounds, zero
symmetric drift, and no continuous velocity martingale part. It obeys
ABR3 and the same deterministic-time moment bounds. A genuine constant
even annular marked channel can be attached to this new law.

The conclusion is a solution of a martingale problem with a BOREL
PHASE-DEPENDENT row. It does not assert that the solution is Markov.
The new law need not retain the original path-dependent source cohorts;
any such cohorts must be defined afresh from its own actual marks.

## ABR2. The compact control structure really is available

Put

 m(dw)=(1 wedge |w|^2) 1_(|w|<M) nu(dw),
 K={k in L-infinity(m): lambda 1_(|w|<M0)<=k<=Lambda,
                                      k(w)=k(-w)}.

Use the weak-star topology on K. Since L1(m) is separable and m is finite,
K is compact metrizable. It is convex and independent of phase state.
The predictable row in ABR1 is a K-valued control, up to the usual
dt dP equivalence. On the algebra

                   D=C_c^infinity(R^2)+constants

define the controlled generator

 A^k f(x,v)=v partial_x f(x,v)
    + integral_[|w|<M] [f(x,v+w)-f(x,v)-w partial_v f(x,v)]
                                                   k(w)nu(dw). (ABR5)

The all-mark linear subtraction is legitimate because the remainder is
O(w^2); evenness makes it agree with the symmetric convention. For each
f in D, A^k f is jointly continuous and bounded in (x,v,k). To check
joint continuity, divide the bracket in ABR5 by 1 wedge w^2. On compact
phase sets this quotient varies continuously in L1(m), by Taylor's
formula and dominated convergence. The remaining k-convergence is
exactly weak-star convergence. In the bounded-jump case the jump term
also has compact phase support after a fixed enlargement of supp f.

A countable smooth core obtained by C2 approximation on increasing
compact sets approximates both f and A^k f uniformly over k. Constants
are included; the domain separates points and is closed under products.
For every fixed k, ABR5 is the generator of the additive kinetic Lévy
law: V is the centered Lévy process with measure k nu, and X is its time
integral. This supplies the fixed-action pre-generator property.

Thus the controlled generator satisfies all five clauses of Condition
1.2 of Kurtz--Stockbridge (2001), with the singular generator B=0 and
the growth function psi=1. This is a statement about the CONTINUOUS
controlled generator ABR5. It does not assert continuity of the selected
Borel row bar k.

## ABR3. Conditional row, forward equation, and exact theorem application

Disintegrate the finite measure

       dt Law(Z_t,k_t)(dz,dk)
          =dt mu_t(dz) eta(t,z,dk)                        (ABR6)

on [0,T] times phase times K. Choose a Borel version eta, and extend it
off the occupation support by any fixed k0 in K. Its barycenter defines
bar k as an element of K; equivalently

       A^(bar k(t,z)) f(z)=integral_K A^k f(z)eta(t,z,dk).

A jointly measurable representative in (t,z,w) can be chosen: first
define the scalar conditional density of the product measure in
(t,z,w), or use its Radon--Nikodym derivative with respect to
dt mu_t(dz)m(dw). The bounds and evenness hold after modification on a
null set, and a fixed even row is used outside that set. Because every
new deterministic marginal equals mu_t, such changes do not alter its
martingale problem.

Taking expectations in the original martingale problem gives

 mu_t(f)-mu_0(f)=integral_0^t mu_s(A^(bar k(s,.)) f)ds.     (ABR7)

The operator in ABR7 is the Borel feedback operator represented by the
continuous controlled generator in ABR5. Corollary 1.12 of the primary
paper gives a solution of this time-inhomogeneous martingale problem
with precisely the marginals mu_t. Its hypotheses are now paid: the
Condition 1.2 checks are in ABR2; eta is a Borel probability kernel;
the local integrability condition is just integral_0^t 1 ds<infinity;
and ABR7 is the required forward equation. One may extend the original
law after T with an independent fixed-action kinetic Lévy law to apply
the corollary on [0,infinity), then restrict back to [0,T].

Primary source: T. G. Kurtz and R. H. Stockbridge, *Stationary Solutions
and Forward Equations for Controlled and Singular Martingale Problems*,
Electronic Journal of Probability 6 (2001), paper 17, DOI
10.1214/EJP.v6-90. The full primary PDF was opened in this run:

https://www.maths.tcd.ie/EMIS/journals/EJP-ECP/article/download/90/90-179-1-PB.pdf

The relevant locations are Condition 1.2 on printed page 5, Corollary
1.12 on pages 9--11, and the compactified construction in Section 3.
The conclusion there is a martingale solution with the specified
marginals, not a strong-Markov selection.

## ABR4. Physical cadlag paths and nonexplosion are paid separately

The primary construction first produces cadlag paths in a compact
embedding of phase space. Its Remark 3.5 correctly warns that inverse
embedding need not preserve cadlag paths without compact containment.
Here bounded kinetic characteristics provide that missing hypothesis.

Use the smooth proper function

             W(x,v)=1+sqrt(1+x^2)+v^6.

Uniformly in k in K, direct expansion of ABR5 gives

                        A^k W<=C W.                      (ABR8)

Indeed the x term is bounded above by |v|, and evenness cancels the odd
terms in (v+w)^6-v^6-6v^5w. The remaining w^2,w^4,w^6 integrals are
finite and give C(1+|v|^4), which is bounded by C W.

Choose smooth increasing concave cutoffs chi_R on [0,infinity), equal
to their argument below R and constant between R and 3R above 2R,
with chi_R(0)=0. Then chi_R(W) is a constant plus a compactly supported
smooth function, and the concavity remainder in the jump generator
implies

             A^k chi_R(W)<=chi_R'(W) A^k W
                          <=C chi_R(W).                  (ABR9)

Enlarge the countable embedding core to include chi_R(W) for integer
R; this preserves all core properties. These test functions then
extend continuously to the compact embedding by their coordinates;
their values at an escaping phase sequence equal their plateau values.
The martingale identities and ABR9 make
exp(-Ct)chi_R(W(Z_t)) a nonnegative supermartingale. The maximal
inequality therefore yields, uniformly in the construction,

 P[path leaves {W<R} before T] <= C_T E W(Z_0)/R,           (ABR10)

with an immaterial numerical adjustment of R for the cutoff. Letting
R increase shows that on each finite time interval the compactified
path stays in one physical compact subset almost surely. The inverse
embedding is continuous on such a compact subset. This proves a
physical cadlag version and rules out escape/reentry at infinity.

Localized coordinate and product tests identify the usual kinetic
semimartingale characteristics. The x-coordinate has drift v and zero
quadratic characteristic, so X=X_0+integral V is continuous. The
v-coordinate has zero drift and jump compensator bar k nu dt; the
Lévy--Khintchine symbol in ABR5 has no Gaussian part. Localized v^2
tests give bounded predictable bracket, and v^6 tests plus localization
give the required H6 maximal bound. In particular the velocity local
martingale is a true martingale. This does not require uniqueness of
the martingale problem.

ABR3 transfers because the new time-state occupation is exactly the old
one. Buffered nonatomicity also transfers whenever it was supplied for
the old deterministic marginals.

## ABR5. Recover a genuine even annular source channel

Fix a symmetric annulus A={a<|w|<b}, 0<a<b<M0, and 0<lambda0<=lambda.
List the finitely many actual A-jumps on each compact time interval.
Attach independent uniform [0,1] auxiliary marks U_j, independent of the
entire phase path, but REVEAL U_j only at its own jump. The enlarged
past filtration contains only the phase past and marks already revealed;
it does not reveal the whole uniform sequence at time zero. Retain an
actual jump (tau,w) when

             U_j<=lambda0/bar k(tau,Z_(tau-),w).           (ABR11)

The retained marked counting measure has deterministic compensator

                   lambda0 1_A(w) nu(dw)dt.              (ABR12)

The finite-intensity exponential-martingale formula shows that it is a
Poisson random measure relative to the enlarged past filtration: for
bounded nonnegative mark tests, its conditional Laplace functional on
a future deterministic interval is the exponential of the corresponding
integral of exp(-test)-1 against ABR12. In particular its mark law is
even and independent of the pre-jump history. Its constant rate is
lambda0 nu(A)>0.

The residual compensator is (bar k-lambda0 1_A)nu dt and remains even.
No independent continuation is substituted after a retained source.
The future remains the actual future of the selected law. Nor is the
retained source declared independent of the entire residual PATH: the
residual state-dependent dynamics can respond to past retained marks.
Only the constant marked intensity and the associated predictable
compensation are used by the source constructions.

This marking does not cure a missing Markov property of the underlying
phase law. Conversely, if a genuine phase right-process family is
obtained by another argument, independent auxiliary marking does not
change its phase law or reveal its future to the past filtration.

## ABR6. What has and has not improved

The original adapted row can be replaced by an actual Borel-feedback
phase row while preserving the entire ordinary graph occupation and
all one-time marginals. This is a legitimate superposition statement,
not merely a formal conditional averaging of the equation.

It leaves one essential gap: neither Corollary 1.12 nor the stationary
Theorems 3.4/3.6 says that the resulting STATE process is Markov. Their
proof approximates by Markov chains, takes weak limits, and identifies
the feedback control by a vanishing continuous finite-variation
martingale. That proves the control identity, not conditional
independence of past and future given the state. A killed/restarted
stationary occupation construction has exactly the same distinction.

Consequently MAC/MAF remain conditional on a Borel-right phase-Markov
realization. The companion support-selection note records why Borel
zero-cost selection and fixed-marginal compactness do not automatically
provide that stronger realization.

## Repository interfaces

- MRP, ROR and PMS: the inherited adapted sharp limit and its genuinely
  Markov finite-interlacing prelimits; their scopes are unchanged.
- MAC/MAF: regular anchored clock and tagged factorization under an
  additional right-process premise.
- AES/PPA/WCP/USP: actual-law conclusions available for the new feedback
  law once its own independent partner and source marks are defined.
- This note concerns the bounded-jump scalar auxiliary reduction. It
  does not silently replace the full untruncated, multidimensional
  mathematical target in launch_message.txt.
