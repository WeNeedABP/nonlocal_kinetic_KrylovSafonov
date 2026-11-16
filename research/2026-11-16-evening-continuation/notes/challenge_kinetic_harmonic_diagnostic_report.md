# Fixed-gap harmonic receiving-energy diagnostic

Date: 2026-11-16 UTC. Author: /root/challenge_geometry.
Identifier: KHD26, version 1.
Status: numerical exploration only. No divergent receiving-energy
mechanism was found in the tested family. No uniform coercive theorem
or native counterexample is inferred from these computations.

## Experiment and actual object being approximated

The source is in
experiments/challenge_kinetic_harmonic_diagnostic.py and
experiments/challenge_kinetic_harmonic_diagnostic_kernel.cpp.
All JSON results are in outputs/challenge_kinetic_harmonic_diagnostic_*.json.

The intended continuous diagnostic is one-dimensional, periodic in
position with period \(2\pi\), and has the original increment-even row
\[
 1\leq q(t,x,v,w)\leq16,\qquad \sigma=1.5.
\]
Use \(g(v)=\langle v\rangle^{-1-\sigma}\),
\(\eta=g^2/\int g^2\), and the FULL natural row
\(Q_g=q\,g(v+w)/g(v)\). Outside \(|w|\leq1\), \(q=1\).
On the small marks a time-piecewise feedback chooses \(q=16\) when
the current signed harmonic value times its paired natural increment
is positive, and \(q=1\) otherwise. The same coefficient is used
for \(+w\) and \(-w\). This locally favors preservation of the
absolute value of the backward field.

The fixed terminal reward is
\[
 Y=\cos(kX_{1/2})
           \exp[-(V_{1/2}/2.6)^8]
\]
on surviving paths, with signed reward zero after an actual exit from
the velocity box \([-4,4]\). Thus every sampled source time in
\([0,1/8]\) has reward separation at least \(3/8\). This reward is
NOT NLA's ungated time-averaged spatial-only reward. The immutable
native bit and its two-color fidelity/nondegeneracy premises have
not been supplied.

The pre-source reference product law, uniform in periodic \(X\) and
with velocity density \(\eta\), is the invariant law of the constant
natural row before the feedback begins. The numerical parent then
evolves under the SAME prescribed feedback as its harmonic field.
The receiving test at each source time replaces only its velocity
by the same \(\eta\). It does not substitute a convenient spatial
parent at later times.

All velocity-box exits go to a cemetery. Their jump rates and
quadratic reward losses are retained. There is no claim that this
killed continuation equals the native complete postexit law.

## Discretization and checks

Velocity marks use their exact stable mass on symmetric grid annuli.
The innermost annulus is replaced by a positive paired-jump
second-moment approximation. Marks beyond the finite quadrature
range are integrated by numerical improper quadrature, with the
ground ratio retained; they become genuine cemetery jumps.
No stable tail is silently dropped.

The velocity step is a positive second-order SSP step with a
conservative step-size restriction, applied to both the harmonic
field and its terminal second moment under the identical frozen
row. The primary position transport uses positive periodic linear
interpolation. It is a Markov grid approximation and introduces
mesh-dependent spatial diffusion. The experiment is therefore a
consistent numerical diagnostic, not an exact continuous full-row
construction or a certified convergence result.

The forward parent is advanced with the exact transpose of every
discrete backward step. The expected terminal reward computed by
the two directions agrees to about \(10^{-17}\)–\(10^{-16}\) in
the accepted runs. All accepted runs keep the forward mass
nonnegative and the conditional terminal variance nonnegative;
the signed harmonic value stays in \([-1,1]\).

The reported source work uses the continuous-in-time grid generator
at macro left endpoints and a Riemann sum over the source strip.
The quantity called future_total_variance is the exact discrete
terminal conditional variance. The separate left-sum estimate of
ordinary velocity work need not equal it: the source quadrature,
time splitting, and numerical spatial-noise contribution remain.
No equality between those two reported numbers is claimed.

## Recorded results

For the fixed spatial mode \(k=1\), reward gap \(1/2\), source strip
length \(1/8\), and \((\lambda,\Lambda)=(1,16)\):

| Velocity nodes | Position nodes | Source receiving work | Future total variance | Ratio |
|---:|---:|---:|---:|---:|
| 33 | 128 | 0.01104845 | 0.02329626 | 0.47426 |
| 65 | 256 | 0.01302277 | 0.02086457 | 0.62416 |
| 129 | 512 | 0.01420792 | 0.02016855 | 0.70446 |

The constant-row baseline at \(33\times128\) gave ratio \(0.28081\).
These three meshes show an increasing finite ratio, not an established
limit or a proof that the ratio is bounded.

A frequency scan at the SAME fixed contrast, fixed reward gap and
source strip used \(129\times1024\) nodes and macro step \(0.005\):

| Spatial mode \(k\) | Source receiving work | Future total variance | Ratio |
|---:|---:|---:|---:|
| 4 | 0.25580912 | 0.18059759 | 1.41646 |
| 8 | 0.57765857 | 0.42950336 | 1.34495 |
| 16 | 0.50256019 | 0.76460318 | 0.65728 |
| 32 | 0.01556228 | 0.80043871 | 0.01944 |

In this tested feedback family, increasing the spatial frequency
eventually damps the fresh receiving energy at the fixed gap.
The scan therefore did not reveal the proposed divergent trace
mechanism. Finite resolution, the fixed velocity box, the specific
feedback rule, and the nonnative reward prevent a stronger conclusion.

The \(65\times256\) SPECTRAL transport shortcut is explicitly REJECTED:
it produced minimum conditional variance \(-0.02847\), negative
forward cell mass about \(-4.73\cdot10^{-4}\), and a harmonic
supremum overshoot about \(0.00569\). Its large apparent instantaneous
ratio, about \(514\), is not mathematical evidence. The failed JSON
is preserved so that this numerical artifact is visible.

## Reproduction and next analytic use

For example, from the repository root:
\[
 \text{parameters: } nv=129,\ nx=1024,\ upper=16,\ mode=8,\
 macro=0.005,\ gap=0.5.
\]
The exact executable command is:

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=2 python research/2026-11-16-evening-continuation/experiments/challenge_kinetic_harmonic_diagnostic.py --nv 129 --nx 1024 --upper 16 --mode 8 --macro 0.005 --gap 0.5 --out research/2026-11-16-evening-continuation/outputs/challenge_kinetic_harmonic_diagnostic_mode8_129.json

The helper shared object is rebuilt in a separate scratch build
directory, not stored as a research source artifact.

No further resolution sweep is justified by the present mechanism.
The productive analytic continuation is to identify how principal-order
state feedback could sustain fine velocity energy over a fixed source
strip despite the fixed future gap. FNT26 and LOR26 give actual
positive receiving-trace results when the residual has, respectively,
finite absolute activity or a strictly subcritical weighted moment.
The diagnostic's principal small-mark feedback generally has neither
uniform premise. Its tested behavior does not establish either
premise and does not pay HBT26's remaining immutable source.
