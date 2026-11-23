# Contact gradients and source-paid bounded acceleration

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **CGA35**.
Status: **written auxiliary candidate; independent audit requested**.

This extends the actual finite constant-reference/contact construction of
RSC35. It does not prove communication, a strong comparison of the native
field on nearby paths, or the target Holder estimate. In particular a
bounded acceleration is an additional, explicitly paid generator term;
it is not being identified with the original even velocity row.

## 1. Exact input and a pointwise contact estimate

Use the full source, true exits, receiving localization and finite mesh
conventions of `contact_reference_split_full_curvature.md` (RSC35), with

    0<G<=1,  delta=1-G,
    (Y+L_k)G>=B_G-A alpha,
    lambda<=k<=Lambda,  k(w)=k(-w),
    c=lambda/2,  eta=lambda-c>0,
    P=(1/2) int (delta_w^2 G)_+ |w|^(-d-sigma)dw,
    N=(1/2) int (delta_w^2 G)_- |w|^(-d-sigma)dw.

Both curvature integrals have their complete receivers. At a smooth
velocity contact of the quadratic upper envelope of G, with curvature
q>0 and p=grad_v G, its supporting parabola gives

    G(v-w)<=G(v)-p dot w+(q/2)|w|^2.             (CGA1)

Since G(v+w)<=1, also

    delta_w^2 G(v)<=delta-p dot w+(q/2)|w|^2.    (CGA2)

For every ell>0 let N_ell be N restricted to ell<=|w|<=2ell.
There is C=C(d,sigma) such that at every contact

    |grad_v G|<=C[delta/ell+q ell
                                  +ell^(sigma-1)N_ell].       (CGA3)

This estimate uses no derivative of k. To prove it when p is nonzero,
integrate CGA2 over the cone-annulus

    ell<=|w|<=2ell,    p dot w>=(|p|/2)|w|.

Its nu mass is c_(d,sigma)ell^(-sigma). On that set the negative
second difference is at least

    (|p|ell/2-delta-2q ell^2)_+.

The resulting lower bound on N_ell gives CGA3, including the case
where the displayed positive part is zero. The case p=0 is immediate.
For d=1 the cone is the half-annulus in the sign of p. No cancellation
of a one-sided first-moment integral is used.

## 2. Literal controlled finite laws

Fix a finite deterministic mesh, and perform exactly the same genuine
velocity contact resets as RSC35, including a reset at the initial time.
After each live reset choose an acceleration b_j, measurable with respect
to the post-reset history, with |b_j|<=B. Hold it constant until the next
mesh time. On that interval evolve by

    dV=b_j dr+dJ^c_r,       dX=epsilon V dr,       epsilon=+1 or -1.

J^c has the constant full symmetric stable row c. This is an explicit
finite construction: conditional on the post-reset history, it is the
constant kinetic stable process with a deterministic polynomial shift.
Its positive-age phase occupation therefore has a smooth density.
An almost-everywhere original source is admissible along this law in
exactly the same sense as in RSC35. No existence or density assertion
for a new SDE with an arbitrary Borel feedback drift is needed.

Stop at the first true source exit or the prescribed horizon T. Include
actual values after any exit jump or exit reset, and do not restart an
exited path. A control is never applied beyond this stop.

At every live source the original source identity gives

    (Y+b_j dot grad_v+L_c)G
        >= B_G+eta N-A alpha-(Lambda-c)P-B|grad_v G|.           (CGA4)

The acceleration is therefore paid from an explicit term of the SAME
original field. It is not free steering of an unchanged jump process.

## 3. The near-contact errors remain literal

Fix alpha, q_0,q_f, ell, a finite source compact and a classical receiving
region containing all contacts and the annulus |w|<=2ell. The positive
curvature P is treated by RSC's finite receiving radius and its paid
exterior tail. The annular N_ell and grad_v G are continuous on the
source compact. On a live interval of mesh Delta the velocity change is
bounded by B Delta plus the stable increment, and the position change
by the true live velocity bound times Delta. Therefore the exact fixed
stage modulus argument in VCR/RSC gives nonnegative occupation errors
xi_P and xi_grad satisfying

    P<=C q^(sigma/2)delta^(1-sigma/2)+xi_P+tail_R,

    |grad_v G|<=C[delta/ell+q ell
                      +ell^(sigma-1)N]+xi_grad,               (CGA5)

    E int_0^rho xi_P dr<=e_P(Delta)->0,
    E int_0^rho xi_grad dr<=e_grad(Delta)->0.                  (CGA6)

These hold for every further honest stopping horizon rho, including a
first feature-loss stop. The errors are not claimed uniformly in the
classical modulus, alpha or ell. A sufficiently fine finite mesh is
chosen only after these have been fixed. The finite annulus in CGA3 is
what makes this gradient passage valid with a rough far exterior.

In CGA5 the full N is retained because N_ell<=N. Only the positive
curvature exterior is replaced by its bounded tail. The original birth,
all negative curvature, and all original jump-energy receivers remain
unchanged.

## 4. A ledger retaining part of the logarithmic damping

Set beta=sigma/2, gamma=1-beta, and use the schedule

    q(r)=q_f exp[-l+(l/T)r],
    q_0=q_f exp(-l),       v_q=l/T,       a=delta/q.

Let C be enlarged once to cover CGA3--5. Assume

    C B ell^(sigma-1)<=eta/8,
    C B/ell<=v_q/8.                                          (CGA7)

Write C0=C_(d,sigma)(Lambda-c). Combining CGA4--5 with the exact
normalization derivative yields, in the integrated stopped sense,

    A_c^b a <= A alpha/q + C0 a^gamma
             -(3v_q/4)a + C B ell
             -B_G/q -(3eta/4)N/q
             +[(Lambda-c)xi_P+B xi_grad+epsilon_R]/q.        (CGA8)

Here epsilon_R is the literal positive-curvature exterior debit, and
is zero in the complete receiving-continuity version. For a>=0,

    C0 a^gamma-(v_q/4)a
       <=K (v_q/4)^(-gamma/beta),
    K=beta C0^(1/beta)gamma^(gamma/beta).                     (CGA9)

Retaining the other half of the normalization damping gives the
following exact inequality at every bounded honest rho<=tau:

    E a(rho)
      +E int_0^rho [B_G+(eta/2)N]/q dr
      +(v_q/2)E int_0^rho a dr
      +E sum_(performed resets before rho)
                             [W/q+(1/2)|Delta V|^2]
        <= E_CGA,                                           (CGA10)

where, with D0=E delta(0,Z_(0-)),

    I_q=int_0^T 1/q dr=(1-exp(-l))/(q_0 v_q),

    E_CGA = D0/q_0 +(A alpha+epsilon_R)I_q
         +K T (v_q/4)^(-gamma/beta)+C B ell T
         +[(Lambda-c)e_P(Delta)+B e_grad(Delta)]/q_0.         (CGA11)

The reset gain is still exactly W+V_q. Hence the same barycentric
variance identity as in RSC pays every sampled reset, including one
that exits. The normalized deficit at the true stop uses q(rho), not
q_f. There is no conditional deletion of exit receivers.

## 5. Parameter ranges and what actually tends to zero

For every fixed sigma>1 and every fixed B<infinity, take any 0<kappa<1
and set ell=v_q^(-kappa). Both inequalities CGA7 hold for sufficiently
large v_q. At sigma=1 the first inequality instead requires the stated
structural smallness C B<=eta/8; the second still holds for large v_q.

Choose q_f=alpha^r, l=c_log log(1/alpha), where r>=0, c_log>0,
r+c_log<1, and assume the inherited initial native deficit D0=O(alpha).
Then every explicit non-tail, non-mesh term in CGA11 tends to zero:

    D0/q_0=O(alpha^(1-r-c_log)),
    alpha I_q=O(alpha^(1-r-c_log)/l),
    v_q^(-gamma/beta)->0,       B ell->0.                    (CGA12)

The receiving radius is chosen next at each fixed alpha, then its
classical stage and finally its finite mesh, exactly as in RSC. With
the stated errors paid, E_CGA tends to zero. The source, total contact
variance, full original birth and full negative curvature consequently
have the same vanishing weighted budgets as before the acceleration.

No fixed nonzero B conclusion is asserted here when sigma<1. The first
inequality in CGA7 is then incompatible with ell tending to zero.
A vanishing B_alpha satisfying CGA7 is permitted by the literal formula.
This is a limitation of the present control estimate, not an impossibility
theorem for every subcritical acceleration protocol.

## 6. Full material and vertical-gradient action on this law

The retained damping in CGA10 improves two useful resource bounds.
By Jensen on probability times time, and CGA5,

    E int_0^tau P/q dr
       <=C T^beta(2E_CGA/v_q)^gamma
                     +e_P(Delta)/q_0+C T R^(-sigma)/q_0
       =:Pi_CGA.                                            (CGA13)

The final tail term is omitted only in the full-continuity version.
Also CGA5 and CGA10 give

    E int_0^tau |grad_v G|/q dr
       <=C[2E_CGA/(ell v_q)+ell T
                        +(2/eta)ell^(sigma-1)E_CGA]
                         +e_grad(Delta)/q_0.                (CGA14)

For the choices in Section 5, this tends to zero. Consequently the
actual acceleration action int |b_j dot grad_v G|/q tends to zero as
well. This is a source-weighted estimate along the controlled law, not
a uniform gradient estimate at arbitrary phase points.

The exact stopped first-order identity gives

    E int_0^tau A_c^b G/q dr<=D0/q_0.

By CGA4 its negative part is bounded by
A alpha+(Lambda-c)P+B|grad_v G|. Its full absolute action is therefore
paid by twice those three negative terms plus D0/q_0. Subtract the
paid terms L_c G and b_j dot grad_v G to obtain the absolute ORIGINAL
material action |YG|. Since |L_c G|<=c(P+N), CGA10, CGA13 and CGA14
show that this action tends to zero in the same weighted form. The
original row action follows from |L_kG|<=Lambda(P+N).

The G^2 calculation is also unchanged in substance: multiply CGA4 by
2G, use the chain energy Gamma_c(G), and absorb the gradient-N term
before dropping its remaining nonnegative 2G N reserve. Normalizing
1-G^2, its damping is at least the damping of delta. The same argument
with doubled error constants pays the complete reference jump energy
and the squared feature increments of all resets. The factor-two margin
in CGA7 leaves the bounds eta/4 and v_q/4 after this doubling; hence the
same absorption and vanishing regime apply. The original energy is
already paid by the inherited Gamma_k(G)<=4B_G.

Stopping CGA10 at the first own-feature loss gives

    P(sup_(r<=tau) [1-G(r,Z_r)]>=zeta)
                                 <=q_f E_CGA/zeta.          (CGA15)

Thus the same native maximal tag survives the explicitly controlled
finite experiment. True exits and compact complementary-product scope
are exactly those of RSC/BCR.

## 7. A gradient consequence for the uncontrolled RSC law at every order

Even when sigma<1, CGA3 is useful on the already constructed B=0 law.
Retain half of the normalization damping in RSC as in CGA8--10, obtaining
an uncontrolled budget E_0->0. At each fixed native stage choose ell
so slowly decreasing that

    E_0/(ell v_q)->0,       ell->0,
    E_0 ell^(sigma-1)->0.                                  (CGA16)

Such a choice exists for every 0<sigma<2. For example, replace E_0 by
max(E_0,v_q^(-1)), and take ell equal to its square root when this
maximum is less than one. Then E_0/ell<=sqrt(max(E_0,v_q^(-1))) and
E_0 ell^(sigma-1)<=max(E_0,v_q^(-1))^((1+sigma)/2) if sigma<1;
the case sigma>=1 is even simpler. Choose the mesh after this ell.
CGA14 proves vanishing normalized vertical-gradient action on the
UNCONTROLLED actual RSC law at every order. It does not by itself
transfer the budget to a law with a newly added drift.

## 8. Precise limitation and archive reconciliation

The old scalar bounded-drift barrier BDS1
(`research/legacy-root/notes/undated/bounded_drift_scalar_barrier.md`,
`fe0f26c881efca2d6d490e785de4d57448596153`) concerns a different
terminal scalar nonconcentration theorem. The subcritical adapted tracker
BAT29 (`geometry_subcritical_bounded_acceleration_tracker.md`,
`75cdd2aac0bb46413cbca32a9f87e233500cd358`) explains why bounded
acceleration alone is not a generic spatial regularity premise below
order one. Neither supplies the present contact-gradient source payment.
Reserved-channel acceleration RCA (`bc268b6cbbb06277f555b181587954994c9e4719`)
is a finite jump-intensity likelihood construction; its steering is not
being replaced by an independently prescribed force with unchanged law.

CGA35 supplies a concrete new controlled native experiment above order
one, and for small fixed acceleration at order one. What remains is an
actual comparison or communication argument for these experiments.
In particular, steering two close paths closer still does not identify
a changing fine native field at their endpoints. Exact phase matching,+a source-paid intermediate law, or an equally strong field comparison
must still be supplied before a target conclusion is justified.
