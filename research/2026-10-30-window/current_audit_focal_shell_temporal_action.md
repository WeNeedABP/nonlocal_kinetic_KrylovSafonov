# Independent audit of the retargeted shell temporal Fourier bound

Date: 2026-10-30. Auditor: `/root/sharp_current`.
Verdict: **NO_GAP_FOUND** in the final frozen source.

Source: `cutoff_focal_shell_temporal_action.md`, Git blob
`9195ef742c3f9b8f84f006cd079134bfb0c064b4` (FAT).
The earlier source `a084026da71c7e0ae2d01abf5778021d59877e01` only
assumed bounded nonnegative rho while its amplitude condition used
a0 plus or minus epsilon. I requested the necessary normalization
0<=rho<=1; the author made that precise change before this audit.
All statements below concern the corrected source.

## AFT1. Actual law and exact Fourier shifts

The deterministic baseline a0-epsilon|b|rho is nonnegative with the
stated positive stable lower bound after normalization. Proposals of
intensity 2epsilon|b|rho, accepted with the displayed cosine probability,
give exactly a0+epsilon b rho cos. Their total expected number is A,
so chronological interlacing is a literal finite-proposal construction.
Evenness cancels the finite-annulus physical drift and preserves the
original transport; no uniqueness theorem for arbitrary Borel laws is
needed.

For Z=X-tV, a velocity jump w changes (Z,V) by (-tw,w), and ordinary
transport cancels. The fixed-frequency scalar exponent is therefore
|eta-t xi|^sigma. The multiplier cosine is
cos(n[e.Z+F(t)e.V]+phi(t)), so its two shifts are exactly

    (xi,eta) -> (xi plus or minus n e,
                  eta plus or minus n F(t)e).

The shell symbol is evaluated at the unshifted jump frequency
eta-t xi. Its modulus is bounded by 2R_rho delta^(-sigma), giving
the two absolute shift coefficients alpha(t)/2. The actual equation
and its measurable pointwise variation-of-constants iteration are
therefore correct, including every nonlinear feedback term.

## AFT2. Scalar-buffer coercivity

The scalar buffer characteristic function is bounded by
exp[-a0 c_(d,sigma) integral_0^tau |eta-s xi|^sigma ds], for every
initial probability law. Its initial characteristic factor has modulus
at most one. Projection onto eta/|eta| and time rescaling reduce the
lower bound to

    inf_z integral_0^1 |1-r z|^sigma dr > 0.

Continuity, coercivity as |z| tends to infinity, and nonvanishing of an
affine function on an interval prove the positive infimum for every
sigma>0. Convexity of the sigma power is not used. The resulting
bound exp(-c|eta|^sigma) is uniform in xi and in the initial phase law.

The buffer is retained unconditionally relative to time tau; conditioning
on the entire buffer path would indeed remove this estimate. The stated
conditional version only conditions before the fresh scalar buffer
and keeps the schedules fixed under that conditioning.

## AFT3. Ordered histories and the global temporal norm

At observation time t the frequency for exp(i n e.X_t) in (Z,V)
coordinates is (n e,n t e). Tracing any k shifts backward gives

    xi_initial=n(1+sum eps_i)e,
    eta_initial=n(t+sum eps_i F(s_i))e.

All intermediate scalar factors have modulus at most one. The buffer
therefore bounds each history by the same stable-shaped function of
t, translated by its own deterministic history-dependent center.
Although the actual shell symbols can depend on final t, replacing
them by alpha(s_i)/2 removes that dependence without changing the
center or the desired upper bound.

For each fixed history its Lp norm on the whole real line is
C_(sigma,p)c^(-1/(sigma p))n^(-1/p). Extending the condition t>s_k
to that line only enlarges the norm. Minkowski and Tonelli are legal
for p>=1 and the nonnegative majorants. The sign sum cancels 2^(-k),
and the ordered simplex integral is exactly A^k/k!. Summing k>=1
gives exp(A)-1. The order-zero term is precisely the scalar comparison
law. The unexpanded remainder is bounded by A^(k+1)/(k+1)!, since
the actual characteristic function has modulus at most one. Thus the
Dyson expansion and its use over all observation times are justified.

Arbitrary finite-valued Borel F and phi cause no problem: the shifts
are measurable and the history centers need not be bounded. A schedule
chosen from the evolving path would not give this closed deterministic
Fourier system and is correctly excluded.

## AFT4. Fixed focus, kinetic scaling and restart limitation

For constant focus T_*, the coordinate Y=X+(T_*-t)V makes the cosine
shift only the Y frequency. The V frequency eta is unchanged by every
history. Finite-dimensional coercivity of the affine function
eta+(T_*-s)xi gives the stated bound with coefficient comparable to
tau[tau/(tau+|T_*|)]^sigma. At observation its unchanged eta is
n(t-T_*)e, so the pointwise focal envelope follows.

With n=delta^(-1-sigma), H=delta^sigma, and total active time O(H),
A=O(epsilon). Squaring the p=2 norm yields temporal energy
O(epsilon^2 delta^(1+sigma)); division by H gives the normalized
O(epsilon^2 delta) bound. It is independent of packet count and
deterministic retargeting. The scalar comparison characteristic is
exponentially small at t>=tau by its exact free kinetic exponent.

The short-restart example is also consistent. Starting a one-burst
law at phase zero a time KH before its focus makes the entire law
and Fourier observable independent of delta after kinetic rescaling.
The inherited nonzero terminal response and continuity in rescaled
observation time give a positive interval of response whose physical
length is a fixed multiple of H. That multiple may depend on the
fixed burst parameters and epsilon, as explicitly allowed. The energy
is thus bounded below by a positive multiple of epsilon^2 H, uniformly
in delta. In the theorem the buffer length is then proportional to H,
and n^(-1)tau^(-1/sigma) is also proportional to H. No contradiction
or unjustified scale-independent 1/n width is asserted.

## AFT5. Exact boundary

The proof controls a deterministic finite-action shell and finite
collections by their total absolute action. SAC has infinitely many
bursts of order-one normalized action, so that total diverges. FAT
does not assign a finite exponential constant to the full cascade,
does not prove spatial occupation regularity for arbitrary rows, and
does not exclude all possible source/label counterconfigurations.

Independence disclosure: I authored the SAC endpoint construction used
for the restart diagnostic. I did not derive FAT's Dyson/coercivity
estimate; its full proof and its use of SAC were reconstructed above.
