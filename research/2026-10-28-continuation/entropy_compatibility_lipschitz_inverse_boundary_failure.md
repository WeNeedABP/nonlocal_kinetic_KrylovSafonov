# A Lipschitz inverse does not lift the canonical sign-current boundary

Date: 2026-10-28. Author: /root/entropy_compatibility.
Status: exact deterministic obstruction using the audited HLG construction.
Independent audit requested. This is not an actual stable kinetic law.

Source: source_hencl_logarithmic_bv_construction.md, Git blob 6b68770293120371608fd2a75f6ead2ab6d948e6,
especially HLG1 and HLG8--9. Its cited independent construction audit
is source_hencl_logarithmic_bv_counter_audit.md.

## ELB1. The two conserved colors and their total CDF

Take HLG's two probability path laws, denoted plus and minus, on an
open physical time interval J. Their position marginals are nonatomic
and have full support at every time. Their spacetime densities rho_+,
rho_- and currents m_+,m_- are locally Lp for any prescribed p<2.
The two densities are segregated. For fixed constants 0<a<=B,

    a<=V_+<=B,           -B<=V_-<=-a

along the respective paths almost everywhere. Hence their actual
continuity equations are

    partial_t rho_i+partial_x m_i=0,

with m_i supported on rho_i and |m_i|<=B rho_i. Put rho=rho_++rho_-,
m=m_++m_-, and b=m/rho on rho>0. Segregation and the velocity signs
imply that b>=a on the plus density and b<=-a on the minus density.

Let H(t,x) be the CDF of the total measure mu_+(t)+mu_-(t), of total
mass 2. Then

    H_x=rho,       H_t=-m=-rho b                       (ELB1.1)

as distributions, and H is locally W1,p. To obtain H_t=-m, integrate
the continuity equation from minus infinity, or use the bounded-speed
path formula against compact tests and then send a spatial cutoff to
infinity. Finite mass and |m|<=B rho remove the constant integration
term. No differentiability of individual density profiles is needed.

The same bounded-speed coupling and nonatomic marginals make H jointly
continuous: CDF values at time t+delta are bracketed by those at time t
and positions x-B|delta| and x+B|delta|. At every time H is strictly
increasing in x because both marginals have full support.

## ELB2. Swap coordinates and identify the canonical sign current

Use coordinates (s,y)=(x,t), and write the same function as H(s,y).
Then

    r=H_s=rho>=0,          p=H_y=-rho b,

so r=0 if and only if p=0 almost everywhere, using |b|>=a on rho>0.
The canonical positive sign current is

    C=1_(p>0)(p,-r)=(-m_-,-rho_-).                    (ELB2.1)

There is no differentiation of a moving partition in this identity:
segregation and the velocity signs identify it directly with the whole
minus-color current. Its divergence in (s,y) is zero by the original
continuity equation. Thus the original current has a finite, indeed
zero, boundary and its nonzero part is noncritical for H.

For epsilon>0 define F(s,y)=H(s,y)+epsilon s. For every y it is a
continuous strictly increasing proper map from R onto R. Its inverse
in s, denoted T(h,y), is jointly continuous and globally Lipschitz on
R times compact subintervals of J, with

    0<=T_h<=1/epsilon,       |T_y|<=B.                 (ELB2.2)

The derivative formulas follow from IHL1 with F_s=r+epsilon and
F_y=p. The same bounds can be checked directly by the CDF bracketing
above. In particular G(h,y)=(T(h,y),y) is a Lipschitz homeomorphism,
with positive Jacobian almost everywhere. Its inverse is the triangular
map (s,y)->(H(s,y)+epsilon s,y), whose first component is AC on almost
every vertical s line. Both maps therefore have the usual null-set
property needed for their vertical area formulas.

Let theta=1_(p(T(h,y),y)>0) and define exactly as in ERI

    H_tilde(h,y)=h-epsilon T(h,y),
    C_tilde=theta(-epsilon T_y,-1+epsilon T_h).

Both H_tilde and G are Lipschitz, and C_tilde is bounded. Moreover

    C_tilde=1_(partial_y H_tilde>0)
                  (partial_y H_tilde,-partial_h H_tilde),
    G_#(DG C_tilde dhdy)=C dsdy.                       (ELB2.3)

The second identity is the direct triangular area calculation, not a
boundary assertion.

## ELB3. The lifted distributional boundary cannot be locally Radon

Suppose for contradiction that mu=div C_tilde were a locally finite
signed Radon measure everywhere in the inverse strip. Smooth base
tests pulled back by the Lipschitz G are admissible against this normal
current: convolve the Lipschitz tests and use uniform convergence
against mu and bounded-gradient convergence against C_tilde. Equation
(ELB2.3) and div C=0 would give

    G_#mu=0.

Preimages of compact physical sets are compact because H is bounded
and epsilon>0. Since G is a homeomorphism, the signed measure identity
forces mu=0, with no cancellation inside distinct fibers available.

The Lipschitz Hamiltonian now permits an ordinary product test.
Pointwise C_tilde dot grad H_tilde=0, so

    div(H_tilde C_tilde)=0.

Push this identity through the Lipschitz G using the same valid normal
current argument. Since H_tilde=H composed with G, it yields

    div(H C)=0.

In the original (t,x) coordinates this is

    partial_t(H rho_-)+partial_x(H m_-)=0.            (ELB3.1)

Here H is bounded and |m_-|<=B rho_-. Integrating with spatial cutoffs
and sending their radii to infinity shows that

    M_-(t)=integral H(t,x) mu_-(t,dx)

is constant in t. It is continuous, since the path laws have bounded
speed and H is jointly continuous, so distributional constancy gives
constancy at every time in J.

But nonatomicity gives the exact identity

    M_-(t)=1/2+P(X_+(t)<=X_-(t)),                     (ELB3.2)

for an independent pair of the two path laws. The relative displacement
D=X_+-X_- increases at speed at least 2a. For t1>t0, the event

    -2a(t1-t0)<D(t0)<0

has strictly positive probability: independent full-support position
marginals give a full-support difference law. On this event D(t1)>0,
while no pair with D(t0)>0 can reverse its order. Consequently the
probability in (ELB3.2) decreases strictly between every two times.
This contradicts (ELB3.1).

Therefore div C_tilde is not a locally finite Radon measure on the
whole inverse strip. In particular it fails to be Radon on some compact
interior neighborhood. This is a failure of reverse normality despite
a Lipschitz inverse coordinate, a bounded canonical sign current,
a Lipschitz transformed Hamiltonian, and zero physical source.

## ELB4. The exact missing Airy hypothesis

This construction preserves the generic IHL inverse-coordinate algebra
r>=0 and r=0 iff p=0, but it does not preserve the Airy origin. To be
H=U_s for a convex W2,1 function with rank-one Hessian, one would need

    U_ss=rho,   U_sy=-rho b,   U_yy=rho b^2.

The additional mixed-derivative compatibility is exactly the original
momentum equation

    partial_t(rho b)+partial_x(rho b^2)=0.

HLG supplies the continuity equation but does not supply this momentum
identity; its velocities are deterministic from the initial rank and
are not martingales. Nor does it supply a positive actual hinge source.
Thus ELB is not a graph-exclusion counterexample or a counterexample to
the target Holder statement. It proves that ERI's inverse regularity,
null-set properties, and canonical sign form alone cannot pay the finite
boundary lift. Any successful lifting theorem must use additional
Airy/momentum or actual-source structure.
