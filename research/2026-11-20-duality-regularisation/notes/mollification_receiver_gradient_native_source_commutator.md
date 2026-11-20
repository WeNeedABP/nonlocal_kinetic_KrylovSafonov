# A receiving-gradient commutator paid by the original native jump source

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **RGC34**.
Status: exact full-tail weighted current estimate in the Riesz range,
with a separate finite receiving/source localization outside that
range. The kinetic mass remains the original measure, not its
potential. No source-row derivative or generic adjoint density is used.

The full RFD34 source
`root_receiver_differentiable_positive_flux_gauge.md`, exact
**23960b06970d64b9cfc76a75f115405c27a212d2**, was read. Its new
receiving derivative supplies the main input. The prior VCC source
`research/2026-11-04-window/core_velocity_observation_colored_current.md`,
exact **73692896ea51051c34296cea82fb197c2dc4f5b7**, and the local
Aleksandrov/Riesz scope check ASC28 **597b7a7e4caa00927dc96026bb6837629023bf57**
were retrieved and read completely. VCC already pays a bounded-jump
observed coefficient-colour current from a velocity-independent
decoder; its horizontal information term remains. The present estimate
instead uses the full original receiving energy and the differentiated
exact matrix gauge, without a velocity observation or deleted law.

## G1. The original row and the positive potential carrier

Fix 0<sigma<2 and d+sigma>2. At one physical (t,x), let mu be any
finite positive source-velocity measure. For each source u let

    K_u(w)=k_u(w)|w|^(-d-sigma),
    k_u(w)=k_u(-w),       lambda<=k_u<=Lambda.     (G1)

Rows may depend arbitrarily and measurably on u and on any retained
incoming history. When histories have the same physical velocity u,
all formulas retain the history inside mu and its own k. For notation
only, that additional incoming variable is suppressed.

Let N_u(w) be the RFD positive matrix gauge for this exact row. Its
operator and receiving derivative satisfy

    L_u phi(u)=(1/2)int N_u(w):D^2 phi(u+w)dw,
    |grad_w N_u(w)|<=C |w|^(1-d-sigma).            (G2)

Define the scalar positive potential

    rho(v)=int |v-u|^(2-d-sigma)mu(du).            (G3)

It is finite almost everywhere and locally integrable. In particular,
uniformly over the centre of every receiving ball B_R,

    int_(B_R) rho(v)dv<=C R^(2-sigma) mu(R^d).     (G4)

This follows by integrating the radially decreasing Riesz kernel over
a ball; d+sigma>2 ensures the kernel decreases at infinity. It requires
no velocity moment of mu. The exact matrix flux is comparable to rho,
but the original kinetic equation still acts on mu.

## G2. Covariant receiving gradient and its exact square estimate

Let g be a bounded classical scalar receiving field. Define its
original receiving source density

    S_g(v)=int |g(u)-g(v)|^2 K_u(v-u)mu(du),
    E_g=int S_g(v)dv
       =int mu(du)int |g(u+w)-g(u)|^2 K_u(w)dw.    (G5)

No source-to-receiver symmetry is being imposed: the kernel in S_g
is always the original row based at u. Assume E_g<infinity; the
inequality below is also valid with an infinite right side.

For each receiving derivative component define the matrix current

    C_(g,l)(v)=int partial_l N_u(v-u)
                                  [g(u)-g(v)]mu(du).          (G6)

The original source compensates the singularity. Cauchy--Schwarz on
the SAME source measure and G1--2 give pointwise almost everywhere

    |C_g(v)|^2
      <= S_g(v) int |grad N_u(v-u)|^2/K_u(v-u)mu(du)
      <= C rho(v) S_g(v).                          (G7)

The second inequality is the exact order identity

    |w|^(2-2d-2sigma)/|w|^(-d-sigma)
                                      =|w|^(2-d-sigma).

Consequently

    int |C_g(v)|^2/rho(v)dv<=C E_g.               (G8)

Use the value zero on rho=0; if mu=0 all quantities are zero. One
can first truncate |w| away from zero and infinity, prove the same
bound with the full rho, and pass by the weighted L2 Cauchy estimate.
Thus G6 defines an actual receiving current in L2(rho^(-1)dv),
including every receiving tail. There is no unexplained principal
value in this compensated current.

Combining G4 and G8 yields the useful local total-variation estimate

    int_(B_R)|C_g(v)|dv
        <=C R^(1-sigma/2) sqrt[mu(R^d) E_g].       (G9)

All constants are uniform over arbitrary incoming row dependence.

## G3. Distributional current commutator and testing

Let b_u=div_w N_u. Define the exact original velocity currents as
distributions

    J_mu=(1/2)int b_u(v-u)mu(du),
    J_(g mu)=(1/2)int b_u(v-u)g(u)mu(du).          (G10)

For sigma>=1 use the original symmetric PV, equivalently subtracting
the test value at the source inside a unit displacement ball. For
sigma<1 the kernels are locally integrable. Then

    J_(g mu)-g(v)J_mu
       =(1/2)int b_u(v-u)[g(u)-g(v)]mu(du)          (G11)

is an ordinary receiving current and satisfies G8--9 up to a
dimensional constant. To verify the distribution identity, pair both
left terms with a compact smooth test. Their identical source-value
PV subtractions cancel exactly, leaving the right side. Products
with g are taken while g is classical, as in the native finite stage.

For every receiving vector test psi with finite right side,

    |int [J_(g mu)-gJ_mu].psi dv|
         <=C sqrt(E_g) sqrt(int rho|psi|^2dv).     (G12)

More generally, G7 can be multiplied by ANY nonnegative receiving
weight W(v), giving

    int W |C_g|^2/rho<=C int W S_g.               (G13)

That weight stays at the receiver in the original source integral.
It cannot be moved to the source without a proof. Bounded tests may
instead be bounded by their supremum against the complete unweighted
native source. This keeps the actual carrier and is especially useful
with the matched-source smallness furnished by FFD/VSB.

## G4. Inverse-power source specialization, with no p restriction

Let U(t,x,v)>=1 be the actual capped arithmetic height field and
F(U)=U^(-p), p>0. Choose

    g(t,x,v)=sqrt(F(U(t,x,v)))=U(t,x,v)^(-p/2).

For every source/receiver pair the exact scalar inequality is

    |g(u+w)-g(u)|^2<=D_F(U(u+w),U(u)).             (G14)

It follows from convexity of a^(-p/2): after division by F(U(u)),
the difference between the right and left sides is
p(a-1)+2(a^(-p/2)-1)>=0, a=U(u+w)/U(u).
Thus E_g in G8 is paid by the ORIGINAL inverse-power Bregman source,
for every p>0. There is no restriction p<=2 or replacement by a
source belonging to a different observation.

Disintegrate the actual kinetic source measure at fixed (t,x), apply
G8 fibrewise in velocity, and then integrate its original (t,x)
carrier. This is valid even if the spatial marginal is singular.
Physical time integration yields the same weighted L2 current bound
by the once-paid total native birth. G9 and time Cauchy--Schwarz give
an L1 local receiving current tending to zero whenever that total
birth tends to zero and the source mass remains bounded.

The receiving source in G14 includes the full exterior velocity
field. No receiving ball, no small-mark truncation and no bounded
velocity trajectory has been substituted into the native energy.

## G5. Localization and the unresolved kinetic interface

The global full-tail potential estimate G3--9 has been stated only
when d+sigma>2. In the remaining one-dimensional orders, the same
square proof works for a receiving-current kernel satisfying
|b_u(w)|<=C|w|^(1-d-sigma) after restricting the INCOMING source to a
fixed velocity ball. On a receiving ball B_R and incoming ball B_L,
the complementary potential mass is bounded by

    C R^d (R+L)^(2-d-sigma) mu(B_L)

when 2-d-sigma>=0, with the evident constant-kernel endpoint.
This is a localized statement, not a global moment assertion. The
remaining incoming tail must be retained separately. If L>=2R and
the receiving ball is centred at zero, the bounded-colour tail current
satisfies the explicit bound

    int_(B_R)|J_tail,g-gJ_tail|dv
      <=C ||g||_infinity R^d L^(1-d-sigma)
                                             mu(|u|>L).      (G15)

The exponent 1-d-sigma is negative in every allowed dimension/order,
so this estimate uses mass only and the actual far-source tail. It
does not assert an all-dimensional positive full Riesz matrix gauge.

G8 controls a RECEIVING velocity-current commutator. It is not a
derivative of the measurable physical source coefficient and does not
bound a general adjoint phase density. Nor does it identify the
physical mass mu with rho, sign the remaining common-current product
g J_mu, or control its kinetic spatial transport. Those are the
precise additional obligations before this source-paid regularisation
can enter a complete local Aleksandrov-type dual argument.
