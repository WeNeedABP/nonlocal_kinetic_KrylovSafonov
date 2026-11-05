# What the stationary fiber argument needs in physical time

Date: 2026-10-26. Author: `/root/fresh_target_attack`.
Status: exact conditional moving-set lemma and entropy reduction;
author checked. No unrestricted parabolic estimate is obtained.

Complete source read: `stationary_holder.md`, blob
`6284deb73f74ef832b40ac7e9d3773ce692776c7`, especially ST2--3.
Also read complete `receiving_energy_transfer_diagnostic_20261026.md`,
blob `d4a3d8252e9a43fd6a3bfc6b9488fdb1c807534d`, and the current
fixed-window tube identity. The latter already identifies a related
unpaid collision flux; the reduction below does not claim to remove it.

## SPF1. The exact stationary feature

ST2 supplies an actual path event E, of fixed probability p_E, on which
the continuous position crosses the entire fixed interval [-a,a],
`a=rho^(1+sigma)`, stays in the admitted square, and has speed at most
R=1/2. Every original small jump is retained.

For a fixed phase-space target A, its velocity-fiber measure h_A(x) has
no elapsed-time argument. Its primitive

    F_A(x)=integral_(-a)^x h_A(y)dy

therefore changes by exactly |A| during the crossing. The ordinary
one-dimensional chain rule gives `R integral h_A(X_t)dt >= |A|`.
The stable lower bound turns this occupation into a lower bound on the
intensity of a velocity jump into A. This is ST3's hitting estimate.
It requires neither a terminal density nor a forward phase-space
uniform-integrability statement.

## SPF2. A genuine moving-target extension with a quantified hypothesis

Use the same actual paths, square, time horizon [0,1], and crossing
event E. Let A be a closed spacetime target with spatial coordinate in
[-a,a] and velocity coordinate in [-rho,rho]. Let h(t,x) be a
nonnegative C1 weight, supported in [-a,a] in x, satisfying

    h(t,x) <= Lebesgue measure {v:(t,x,v) in A},
    0<=h<=2rho.

Set

    F(t,x)=integral_(-a)^x h(t,y)dy,
    m=inf_(0<=t<=1) integral_(-a)^a h(t,x)dx,
    V_F=integral_0^1 sup_x |partial_t F(t,x)|dt.

Then the probability P_A of hitting A by time one before domain exit
satisfies

    P_A >= [lambda p_E/(R(1+2rho lambda))] (m-V_F)_+ .  (SPF2.1)

Here the process may have arbitrary time-dependent measurable
increment-even coefficients, using the same literal constant-small-jump
construction and uniform cutoff range as ST2. The target and h are
deterministic; no path-dependent target is asserted.

Proof. On E, choose a left-to-right crossing segment [s,t]. Its endpoints
have X_s<=-a and X_t>=a. The chain rule gives

    m <= F(t,X_t)-F(s,X_s)
       = integral_s^t [F_t(r,X_r)+X'_r h(r,X_r)]dr
       <= V_F+R integral_0^1 h(r,X_r)dr.

No monotonicity of the crossing segment is required. Let tau be the
first target hit, domain exit, or time one. On E there is no domain
exit. Removing occupation after a target hit loses at most 2rho per
hit path. Therefore

    E integral_0^tau h(r,X_r)dr
       >= (p_E/R)(m-V_F)-2rho P_A.

Before tau the receiving velocity fiber lies at increments of magnitude
less than one from the admitted source velocity. Its actual jump
intensity is at least lambda times the fiber measure, hence at least
lambda h. There is at most one jump that first enters A. The same
nonnegative compensator localization as ST3 gives
`P_A>=lambda E integral_0^tau h`. Rearranging proves the asserted
bound when m>V_F, and nonnegativity covers the other case.

Thus a small temporal variation of the SPATIAL PRIMITIVE is enough;
a pointwise bound on the solution's time derivative is not the needed
formulation. This is a conditional extension, since no structural bound
on V_F for general solution level sets is proved here.

## SPF3. The time derivative can be eliminated exactly, but a flux remains

Write the physical-time equation as

    f_t+v f_x=L_K f+h_source.

For a smooth convex entropy eta and a smooth compactly supported
receiving density psi(v), define

    H_eta(t,x)=integral psi(v) eta(f(t,x,v))dv,
    J_eta(t,x)=integral v psi(v) eta(f(t,x,v))dv,

and the nonnegative jump entropy defect

    D_eta(f)(t,x,v)=integral [eta(f(v+w))-eta(f(v))
                         -eta'(f(v))(f(v+w)-f(v))] K dw.

All statements can first be made on a compact classical region and
with a fixed increment cutoff; the symmetric small-increment limits
then follow for each classical test. The exact identity is

    partial_t H_eta+partial_x J_eta
       = integral psi L_K eta(f)dv
         -integral psi D_eta(f)dv
         +integral psi eta'(f) h_source dv.         (SPF3.1)

In particular, for the primitive over [a_0,x],

    partial_t integral_(a_0)^x H_eta(t,y)dy
      = J_eta(t,a_0)-J_eta(t,x)
        +integral_(a_0)^x integral psi L_K eta(f)dv dy
        -integral_(a_0)^x integral psi D_eta(f)dv dy
        +integral_(a_0)^x integral psi eta'(f)h_source dv dy.
                                                        (SPF3.2)

This treats the time derivative by the equation, not as an independently
bounded source. The entropy defect has a favorable sign in this
orientation. The signed receiving collision average, however, remains.
Increment evenness does not make it vanish after velocity integration.
Moving L_K onto psi would require its actual source dependence in v and
would introduce the uncontrolled adjoint defect. The original target
does not impose the balance that would remove it.

Formula SPF3.2 also retains the ordinary boundary transport flux.
Bounding that term separately need not be sharp enough at a kinetic
small scale. A successful extension must exploit the complete identity,
not simply label every term on its right a bounded error.

## SPF4. Why the existing energy comparison does not yet bound this flux

RET5 already gives smooth d=1 snapshot functions and fixed-ellipticity
increment-even kernels for which a smooth receiving average of L_K f
diverges while source energy tends to zero. A slightly different
amplitude choice in that SAME calculation shows a stronger diagnostic.

In RET5 choose `a_n=n^(-3sigma/4)`. Then its signed receiving current has
magnitude comparable to `a_n n^sigma=n^(sigma/4)`, tending to infinity.
Replacing its coefficient `1+eta sin(nv)` by `1-eta sin(nv)` reverses
the leading current sign and keeps the same fixed ellipticity bounds.
The full stable Dirichlet energy of its compactly supported f_n obeys

    integral_R Gamma_(K_n) f_n(v)dv
       <= C a_n^2 (1+n^sigma) <= C n^(-sigma/2),   (SPF4.1)

which tends to zero. To verify the upper bound, write f_n as the sum
of a fixed smooth cutoff and that cutoff times sin(nv), with amplitude
a_n. For increments |w|<=1/n, the L2 translation difference is at most
`C a_n n |w|`; for larger increments it is at most C a_n. Integration
against |w|^(-1-sigma) gives C a_n^2 n^sigma. The upper stable bound on
K_n suffices, and the compact cutoff contributes only C a_n^2.

Thus even adding an unweighted global receiving-energy bound does not
justify a generic linear collision-current estimate. This remains a
SNAPSHOT statement: the functions have not been given a uniformly
bounded kinetic source on a fixed interior time window. Their large
instantaneous current is not a counterexample to a possible integrated,
solution-specific estimate for SPF3.2. Nor does this rule out an entropy
choice whose algebra uses additional information from the actual
solution. It only locates the precise term that such an argument must
control.

## Current conclusion

The stationary proof extends quantitatively to moving targets with the
primitive-variation hypothesis SPF2. The exact PDE entropy calculation
replaces that variation by boundary transport, a favorable entropy
defect, and a rough signed collision current. No bound for the latter
on the required actual solution record is obtained. The available
source-specific tube identities preserve this same unresolved term;
the full parabolic target is not proved by the stationary mechanism as
it currently stands.
