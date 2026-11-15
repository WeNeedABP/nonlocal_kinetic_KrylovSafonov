# Root audit of the native quadratic sector cancellation

Date: 2026-11-15 UTC. Reviewer: `/root`.
Candidate QSD v1:
`../notes/spatial_native_quadratic_sector_cancellation_and_uncolored_adjoint_gate.md`,
Git blob `b2a3a73f191efa766fc21411a36ad74e2e478f8c`.

**Verdict: CHECKED / NO_GAP_FOUND in the stated native identity and
conditional reduction. QSD20 remains open.** This is not an unrestricted
regularity theorem and does not supply a sign for the remaining current.

I read the complete candidate, GBC v1 and its independent audit, and
used the GSL source/ground identities that I had previously checked
in full. I checked the new semimartingale step and recomputed its
product algebra separately. This is a written mathematical review,
not formal verification.

## The full Doob--Meyer loss is necessary and is retained

The bounded native supermartingale F(r,Z_r) is of class D on the fixed
horizon. Its deterministic field is continuous and the Poisson-built
state process is quasi-left-continuous. In the usual driver filtration,
square-integrable martingales have compensated-Poisson representations;
there is no continuous martingale component or predictable martingale
jump. An independent initial sigma-field does not change that assertion
after conditioning on its initial variables. Consequently the
predictable increasing Doob--Meyer compensator K has no jumps.

This does not say K is absolutely continuous. QSD correctly keeps its
entire measure. At a physical jump Delta M=Delta F, and compensation
gives the full predictable bracket Gamma_Q F dr. Rejected proposals
have zero state increment and contribute zero to this bracket. The
conditional GBC bracket bound therefore applies after each literal
source state. The conditional loss bound is

    E(K_T-K_s) = F(s,z)-E F(T,Z_T)
              <= F(s,z)-U(s,z) <= H_i(s,z).

The last inequality is valid for both colors: for color zero use
F-U<=F; for color one use F-U<=1-U<=1-F^-. No receiving or shifted
source law is introduced here.

## Independent product calculation

Set H=U at the Galilean shear, delta=H-F, rho=g_e/g and b=q-q_e.
The actual drift of H is

    L_b^(g_e)H-rho^(-1)Gamma_q^g(rho,H).

The actual drift of rho is rho R_q. Apply the semimartingale square
formula to delta, then the full jump product formula to rho delta^2.
Its pre-cancellation drift is

    2rho delta L_b^(g_e)H
    +rho Gamma_q^(g_e)(delta)+rho R_q delta^2
    -2delta Gamma_q^g(rho,F),

and its additional finite-variation measure is 2rho delta dK. The
ground change in the first square is essential: the third jump-product
term supplies Delta rho times (Delta delta)^2. Together with the old
square it changes rho(v)g(v+w)/g(v) to g(v+e+w)/g(v), precisely the
coefficient of rho Gamma_q^(g_e).

Writing H=delta+F and using the exact square identity gives

    2delta L_b^(g_e)delta
          =L_b^(g_e)(delta^2)-Gamma_b^(g_e)(delta).

Thus the positive remaining square has coefficient q-b=q_e. The
ground product identity rho L_b^(g_e)F=rho L_b^gF+Gamma_b^g(rho,F)
changes the last cross coefficient from -q to b-q=-q_e. This recovers
every term and sign of QSD8. In particular there is no unaccounted
row-difference square estimated in absolute value.

For the limiting F, its original even paired action and jump bracket
are defined at the actual senders by the already established native
absolute-curvature and bracket budgets. The identities above hold for
those paired expressions; an ordinary derivative of F is not assumed.
The smooth fixed-stage H and the changed-ground estimate give absolute
integrability of the remaining paired square action after the full e
average. Stopping and subsequent delocalization are therefore paid.

## All remainders use the same counted sources

The full stable average of rho is bounded uniformly by P_a g/g.
It pays the actual L_b^gF term through A_gF and pays the whole K measure
pathwise before expectation. The changed-ground cross term is bounded
by C sqrt(Gamma_Q F), using the full mark Cauchy--Schwarz argument
from GBC6--7. The large receiving tail is included in its second
factor. Integrating conditional budgets against the actual finite
source/time measure gives exactly

    C[d_src+sqrt(M_src d_src)].

The possible dependence of q_e and delta on e does not alter the
bound, since their absolute bounds are structural. No source
multiplicity is dropped and no first shear moment is required.

## Endpoint faces and the positive square

For each color, delta^2=(h_i at the shear-f_i)^2. The displayed lower
bound by h_i^2-2f_i and upper bound by 2h_i+2f_i are valid on [0,1].
The same-source bound f_i<=H_i pays the original endpoint correction.
GSL's genuine later reset kernel places both colors at the same output
phase and time; h_0^2+h_1^2>=1/2 then gives the source floor c_a/2.
At the terminal anchor the spatial shear vanishes, so the previously
proved time-averaged stable velocity smoothing pays the other face.
For color one the terminal original F error is bounded using F>=U
and the harmonic identity for U, rather than a false supermartingale
statement for 1-F.

The positive clock makes (R_q+C_0)rho delta^2 nonnegative. Hence the
Dynkin identity yields exactly QSD15--16. Also q_e>=(lambda/Lambda)q
and |a-b|^2>=|a|^2/2-|b|^2 retain the claimed fixed fraction of GBC's
positive square. Averaging the receiving ground first bounds the
subtracted F square by the actual Gamma_Q F budget. This step has no
small-contrast premise.

## Scope of the uncolored adjoint gate

Both colors have the identical delta^2, so their source-descendant
measures can genuinely be summed into the positive uncolored Omega.
This does not turn Omega into a product or shear-invariant measure.
Direct multiplication by the ground gives

    rho L_b^(g_e)phi
       =g^(-1)[L_b(g_e phi)-phi L_b g_e].

This proves QSD19 on suitable smooth tests. QSD correctly defines the
native nonsmooth test by its already integrable paired action, and
does not claim convergence under arbitrary mollification against an
unknown density. The nonlinear test is nonnegative, but the signed
coefficient b and its adjoint action still have no established sign.

The accepted reduction is therefore

    c_a/2+S_a <= C[d_src+sqrt(M_src d_src)]-Z_a,
    S_a >= (lambda/(2Lambda))V_GBC-C d_src.

To finish this route one still needs QSD20, for these exact sources,
harmonic reward, native Bellman field and complete occupation. A
generic translation-entropy or uncolored-density estimate cannot be
inserted without a separate proof. The next test is the full
Fokker--Planck comparison of weighted original and sheared occupations,
with both literal source terms and any regularization cost retained.
