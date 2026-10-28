# Independent audit of the large-parameter quadratic clock

Date: 2026-10-28. Auditor: /root/minty_boundary.
Source: general_closure_quadratic_large_parameter.md,
Git blob 7bb3eb14baa8f3b8dec77f48a396b77814b220f5.
Outcome: NO GAP FOUND in QLP1--6 at 0<sigma<1, with the explicitly
retained original-classical and LSP interfaces. The unrestricted
coefficient class is not covered.

The complete QLP source, QPH, ASC and XIH were read. SDF's complete
statement and flow calculation were read; its separately audited
Fourier theorem is used in exactly its subcritical finite-variation
scope. The following checks were independently reconstructed.

1. Normalization L=|a|+|q| gives a limiting affine b(t)=c+dt which is
not identically zero. A buffered interior interval avoids its at most
one zero. No division by d or q is used, so the q=0 and negative-sign
branches remain covered. A global monotone h agreeing with s²/2 only
on the chosen signed interval has a derivative bounded away from
zero with fixed sign; its mark transformation is therefore genuinely
one-to-one for every receiver, including exit jumps.

2. The exact finite-variation calculation gives
E1=b_n(t)V1+V1²/(2L_n)-d_n X1 while on that branch. Its continuous
part cancels, and the jump map is the displayed global map in QLP2.3.
At a fixed (y,E), the departure s is recovered from the selected
signed square root; the old coefficient arguments are precisely
(L_n epsilon y,E_perp,w). Thus neither V1 nor physical arrival time
remains hidden. The clock factor 1/|s| and global mark-Jacobian bounds
preserve the stable lower and upper bounds uniformly. Loss of evenness
is harmless only because SDF1 is invoked with sigma<1 and zero
continuous drift; no supercritical claim is made here.

3. Differentiating U1=L_n[t-T_n(theta)] with y=epsilon theta gives
L_n[B^{-1/2}-A^{-1/2}] for both signs of epsilon. Its E1 derivative is
-B^{-3/2}. The full transport Jacobian is lower triangular, with the
stated determinant -B^{-(d+2)/2}. The apparent factor L_n disappears
from derivative and mean-value estimates. A and B stay uniformly
positive on the buffered clock interval and retained E ball, giving
all of SDF2's time-Lipschitz and C2 transport bounds.

4. Initial clock values depend on the known initial state but differ
from epsilon phi_n(t0) by O(1/L_n), uniformly on the common compact
phase box. Choose the clock interval with a buffer around these
starts and choose later planes a fixed positive distance ahead. Each
conditional initial-state estimate then has a common positive elapsed
clock length, so integrating its Fourier bound is valid. Initial U
coordinates contribute only unit Fourier factors; no future-event
conditioning is used.

5. Fixed E confinement bounds G1 and hence U1. The two exact recovery
identities in QLP4.1 then bound X1 and V1. Their denominator s+s0 has
fixed sign and magnitude bounded below. Transverse bounds follow from
E_perp=V_perp and its additive transport. Consequently surviving
arrival times remain in the physical buffers, with O(1/L_n) distance
from the deterministic inverse phase time.

6. On a Skorokhod realization of convergent raw paths, velocities are
uniformly bounded on each compact interval and positions converge
uniformly. Therefore the global h map eventually stays on its quadratic
branch there, giving J1 convergence to E1=b(t)V1-dX1. Multiplication
by the smooth b(t) and addition of continuous X preserve this passage.
The limiting clock is deterministic and strictly increasing. A generic
ball radius excludes atoms of its running maximum for almost every
arrival plane; absence of fixed-time jumps handles endpoint evaluation.
Strict survival passes forward, and prelimit survival cannot converge
to a path that strictly exited earlier. Thus the limit is the SPECIFIC
confined Q marginal, not an unidentified weak killed law.

7. Common open spatial support can be seen directly. Start both tags
in the same tiny phase box with a strict E-ball margin. After a short
transition choose an almost constant original velocity v in a small
open ball. For an exactly constant v,
 b(t)v1-dX1(t)=b(t_start)v1-dX1(t_start)
is constant along that segment. Hence these controls retain a strict
E margin while varying their integrated position over an open ball.
Shrink the initial phase box and transition time to obtain one smaller
endpoint ball common to every initial state in the box. Actual stable
velocity tubes pay positive probability for its every open subset under
both tags. This uses Q's actual characteristics, not Markov uniqueness.
The limiting spatial change (-X1/b(t),X_perp) is invertible; smooth
tagged densities, common open support and LSP segregation contradict.

8. The finite-(a,q) alternative extends to every d without a scalar
shortcut. Transform W=a+V1+qt by E1=h(W)-qy and keep E_perp=V_perp.
The arrival transport is (1/W,E_perp/W); on the positive retained
branch its E-Jacobian has first diagonal -W^{-3}, transverse diagonals
W^{-1}, and determinant -W^{-(d+2)}. SDF2 therefore applies as a vector
estimate. Its fixed E killing becomes a smooth moving physical domain,
with the generic-boundary passage already specified in SDF/QPH.

These checks cover all bounded and unbounded parameter subsequences
within the stated quadratic-phase class. The restriction excluding an
independent time argument or a V1 argument in kappa is indispensable
for item 2 and is correctly retained in the source.
