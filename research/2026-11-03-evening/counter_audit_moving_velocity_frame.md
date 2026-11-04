# Independent audit of the moving velocity-frame symmetry theorem

Date: 3 November 2026. Auditor: `/root/counterexample`.
Source: `root_moving_velocity_frame_symmetry_holder.md`, frozen Git blob
`f8d40d09da8b99a9385b266c15641b782f132afc`.
Verdict: **NO_GAP_FOUND** in the stated proper-class theorem.

The complete source was read and its new algebra reconstructed from
physical coordinates. The supporting BVS and RCG interfaces were
independently audited in this window at the exact versions cited by
MVF. No general-kernel resolution is asserted.

## 1. Full moving-coordinate chain rule

With physical v held fixed, write w=O^T(v-b). Differentiating O^T O=Id
in time or any spatial coordinate gives

    (partial O^T)O=-O^T(partial O).

Consequently, at v=b+Ow,

    (partial_t+v.D_x)w
      =-O^T(b_t+D_x b b)-O^T D_x b O w
       -O^T(O_t+b.D_x O)w
       -sum_i (Ow)_i O^T(partial_(x_i)O)w.

This is precisely -a-Aw-Q(w) in MVF4. Substitution into the ordinary
chain rule for f gives MVF5 with the correct transport and frame-drift
signs. In particular no term involving the spatial derivative of the
center, the temporal derivative of the frame, or the spatial derivative
of the frame has been omitted.

The matrices Omega_i and Omega are skew because the corresponding
orthogonal-frame derivatives satisfy the displayed identity. Q is
homogeneous quadratic, so it belongs to the explicitly assumed MVF2
class regardless of the magnitude of those derivatives.

## 2. Exact source average

The fixed-frame identities G(R_j w)=G(w) imply

    G_t(R_jw)=G_t(w),    D_xG(R_jw)=D_xG(w),
    D_wG(R_jw)=R_j D_wG(w).

At the actual source b+O R_jw, the variable transport term is
(O R_jw).D_xG and the center-acceleration term is
-a.(R_jD_wG). Their averages vanish by sum p_j R_j=0.
The quadratic term is

    -[R_j^T Q(R_jw)].D_wG,

so MVF2 cancels it exactly. The surviving linear matrix is
sum p_j R_j^T A R_j. Taking its symmetric part removes every
conjugate of the skew Omega and leaves the conjugates of
O^T sym(D_x b)O. The bound ||sym Abar||<=L follows from
orthogonality and convex averaging. A bound on the full matrix
Abar would be false in general and is correctly not used.

## 3. Singular values, rather than the full matrix norm

Along x'=b, solve P'=-Abar P, with final value Id. The coefficients
are continuous on each fixed compact characteristic strip because
b and O are C1. Individual derivative bounds ensure existence there;
they are not asserted to be structural.

For z=P_s y,

    (d/ds)|z|^2=-2 z^T sym(Abar)z.

Integration in either time direction gives the two-sided singular-value
bound e^(-L|s-t|)<=|P_s y|/|y|<=e^(L|s-t|). This also proves
invertibility and the same bound for P inverse. The estimate does not
require matrices at different times to commute. The skew part may
rotate arbitrarily fast without altering this calculation.

The derivative of U(s,y)=Ghat(s,x_s,P_s y) is exactly
(partial_t+b.D_x)Ghat-(Abar w).D_wGhat, evaluated at w=P_s y.
Thus the sign in the ODE removes, rather than doubles, the linear drift.
Changing marks by P_s contributes |det P_s| and |P_s z|^(-d-sigma);
the displayed fixed stable bounds in MVF11 follow from the singular
values. Increment evenness is preserved. Neither a derivative of P
in a coefficient estimate nor time regularity of the transformed
multiplier is needed.

## 4. Locality, essential norms and physical time

The radial cutoff is invariant under all R_j. At |w|<3/4 the physical
source lies in B_(7/8); physical marks below 1/16 remain in the original
classical region. Truncating the TRUE tail first costs C Lambda M.
The local inner extremals and the original material derivative are
continuous, which transfers the essential-source inequalities to
the actual symmetry sources. Restoring the bounded auxiliary tail
costs another fixed multiple of M. No continuity of the true exterior
is presumed. Orthogonality preserves every velocity radius here.

The remaining geometry is exactly the audited RCG geometry:
(51/50)(47/64)<3/4; physical B_(9/16) gives frame radius at most
11/16<23/32. The center flow remains in the spatial buffer because
|b|<=1/8. Rapid frame rotation causes no spatial displacement.
The ordinary parabolic argument is applied only on these source
compacts. Its bounded receiver tails do not require structural bounds
on derivatives of Ghat outside them.

The velocity rescaling at r=min(1/512,(H0/2)^(1/sigma)) gives the same
C[(1+L)^(beta/sigma)M+H] velocity seminorm as RCG. At the terminal
time P_t=Id, and O(t,x) is an isometry between the physical velocity
pair and the frame pair. Finally VM25/VSI is applied to the ORIGINAL
equation, so the time modulus is not obtained by composing a modulus
with a rapidly moving frame. This verifies the claimed independence
from b_t, O_t and D_x O.

## 5. Finite algebraic example and a possible strict strengthening

For two-dimensional rotations, one matrix entry has Fourier
frequencies +1 and -1 in its angle. Entries of R^T Q(Rw) are cubic
in those entries, so their frequencies are among -3,-1,1,3. Uniform
averaging over the fifth roots of unity kills every such frequency,
as well as the first moment. The fivefold example therefore satisfies
the exact written MVF assumptions and contains no minus identity.

The theorem's all-quadratic condition is sufficient but stronger than
the actual chain rule needs. Indeed w.Q(w)=0 because every Omega_i
is skew. Only TANGENTIAL homogeneous quadratic vector maps need be
killed. In dimension two every such map has the form ell(w)Jw, where
ell is a linear form and J is the quarter-turn matrix. For orthogonal R,

    R^T J R=(det R)J,
    (det R)R=J R J^(-1).

Therefore a balanced collection already gives

    sum p_j R_j^T Q(R_jw)
      =Jw ell((sum p_j(det R_j)R_j)w)=0.

This would permit moving threefold frames as well. It is not a flaw
in the frozen theorem: that theorem explicitly assumes the stronger
MVF2 and only says that its stated all-quadratic argument does not
cover C3. The tangential refinement is a separate possible extension,
not silently included in this receipt's frozen scope.
