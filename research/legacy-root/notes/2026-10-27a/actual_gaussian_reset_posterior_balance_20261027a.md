# Exact posterior balance with genuine Gaussian velocity resets

Date: 2026-10-27. Author: `/root/physical_winners`.
Status: complete algebraic auxiliary candidate; independent reconstruction
requested. It isolates the actual renewal term left after FGR and FPG/GFP.
No smallness of later evolved currents is asserted.

## GRB1. Actual tagged law and the fresh receiving law

Let Q be FGR's equivalent law, with original predictable even stable kernel
K and genuine Gaussian receiving resets of fixed rate q. Retain the exact
LSP spatial label I=chi(t,X_t) for dt tensor Q-almost every point. Let rho_t
be the phase law and rho_t^I its I-colored submeasure. Their common spatial
marginals are denoted mu_t and mu_t^I. The fresh reset receiving laws are

    rhohat_t=mu_t tensor gamma_tau,
    rhohat_t^I=mu_t^I tensor gamma_tau.                  (GRB1.1)

Because I is current-position measurable, averaging K conditionally on
(t,X,V) under the mixture gives the SAME coefficient in the two tagged
forward equations. This is only a forward marginal identity, not a common
Markov-semigroup assertion. The exact equations contain the additional
source/sink pairs

    q(rhohat_t-rho_t),  q(rhohat_t^I-rho_t^I).          (GRB1.2)

The initial-label mean pi=E I is constant. All posterior energies below are
centered by pi^2.

## GRB2. One identity for either unrevealed observer

The identity is valid for either of the following observer choices.

1. The full-phase standard reflected copy O=(X,V)+G_h from SFC.
2. The future-position observer O=X+hV+C_h, with independent isotropic
   stable C_h whose exponent is the original additive stable exponent
   integrated with weight r^sigma over 0<r<h. Thus its derivative supplies
   A h^sigma L_x, where the original additive velocity amplitude is A.

Fix 0<A<=lambda/2 and use K_res=K-A nu_sigma for the original residual
physical current. In the second case the original vertical jump w appears
as observed shift h w. Its h derivative from the hidden hV exactly cancels
the physical transport derivative from X'=V; the derivative of copied
stable noise is the stated additive reference. This gives the same directed
transport sign as SFC.

Let p,q_I,m=q_I/p be the actual observed density, colored density and
posterior; use hats for the receiving law (GRB1.1). Put

    E=int p(m-pi)^2,
    Ehat=int phat(mhat-pi)^2,
    Dhat=int phat(mhat-m)^2>=0.                         (GRB2.1)

At every positive horizon the exact weak/perspective balance is

    (partial_t-partial_h)E
          =T_res+q(Ehat-E-Dhat).                       (GRB2.2)

Here T_res is evaluated with the ACTUAL evolved prior and its ACTUAL old
posterior. There are no live field increments or sources: the initial I is
immutable. Its current-position measurability supplies the common tagged
forward kernel and the fine observation trace, rather than an artificial
smooth-field chain rule.

To verify the reset term directly, its first variation is

    q[int(2m qhat_I-m^2 phat)-int p m^2].

Complete the square in the first integral:

    int(2m qhat_I-m^2 phat)=int phat mhat^2-Dhat.

The common centering constant pi^2 cancels. This proves its exact sign and
normalization. In particular the reset current is at most q(Ehat-E), but
is NOT generally equal to that difference; the nonnegative Bregman/Jensen
remainder Dhat must be retained.

## GRB3. All four rectangle edges remain

For 0<h_0<H and physical times 0<t_0<t_1<T, integrate GRB2.2 to obtain

    int_(h_0)^H [E(t_1,h)-E(t_0,h)]dh
       +int_(t_0)^(t_1)[E(t,h_0)-E(t,H)]dt
       =int_(t_0)^(t_1) int_(h_0)^H T_res dh dt
          +q int_(t_0)^(t_1) int_(h_0)^H(Ehat-E-Dhat)dh dt. (GRB3.1)

At almost every physical time, the exact spatial label implies

    E(t,0)=Ehat(t,0)=Var(I)

for BOTH observer choices. This is the usual bounded-label approximate-
identity/conditional-expectation trace and does not impose a rate. Thus the
h_0 edge converges by dominated convergence after physical-time integration.
The boundary at h=H and the two physical-time edges are not discarded.

In particular, a negative reset current makes the positive current required
from the original residual larger; it does not itself close the equality.
Any argument based on repeated resets must control the displayed actual
T_res or prove a sign/size relation strong enough to absorb the whole reset
and boundary expression.

## GRB4. The precise fresh-receiver input and the surviving renewal issue

At a fresh receiving law with compact spatial support, FPG (full phase) or
GFP (future position) gives a small ENTIRE absolute passive original-kernel
budget when the receiving Gaussian variance is large. Both the receiver
prior and its own posterior occur in that theorem.

The term T_res in GRB2.2 instead uses the evolved rho_t and its own
posterior m. The source term Ehat uses the receiving prior, but its first
variation is tested by the OLD evolved posterior; the square-completion
remainder Dhat records exactly this distinction. Replacing T_res by a
frozen receiving current would therefore change both its prior and its
posterior and is not an application of FPG/GFP.

One may disintegrate the actual law by its last reset time or age. At birth
each such cohort has the correct Gaussian receiver product, but later
controls may depend on the entire history and each cohort evolves away
from that product. Moreover quadratic posterior energy is convex in the
joint uncolored/colored measure. Revealing the cohort age introduces a
nonnegative posterior information gap; its evolution is another reveal
term, not an identity that removes the old mixed-current obstruction.
No common cohort kernel or vanishing age-reveal term is assumed here.

This exact balance is compatible with all audited receiver estimates. It
shows precisely what a future renewal argument must pay, while preserving
the stronger fact that FGR's reset events are actual physical events and
incur no fictitious Gaussian-observer entropy charge of the AGC type.
