# The exact whole current and entropy work in the short-slab limit

Date: 2026-11-03. Author: `/root/entropy_gate`.
Status: auxiliary limit calculation; independent audit requested.

This continues ASL, keeping the same actual restarted tilt and the
same sequential observation order. It identifies what remains after
the raw quadratic pressure vanishes. It is not a born-subcurrent
lifting theorem or a counterexample to the stable-row target.

## SLC1. Data and the explicit limit chart

Use ASL1--7 at frozen blob
`44fd5c2d48911aaaf868987600c79254f59fb42c`, independently audited in
`trace_audit_actual_short_slab_tilt_limit.md`,
`68c79f84e0c050ad7556751761a38023b7a50114`.
Keep all its scalar bounded-jump, finite-moment, initial nonatomic
whole-graph scope. Write lambda=lambda_0 and theta=(t-s)/h.

The stretched chart limit is

    y_1=s+1+theta-M_0 A_s(x),
    y_2=x+M_0 F_s(x),
    x=g(y_2),
    Theta(y)=y_1-s-1+M_0 A_s(g(y_2)).                 (SLC1)

Let r(y_2)dy_2 be the pushforward of rho_s, as in ASL19. Set
u=u_s(g(y_2)) and D(theta)=C-lambda e^theta. The limiting marked
occupation has density

    ntilde_y(dv)=r(y_2)[D(Theta)delta_u(dv)
                     +lambda(e^Theta-1)Gamma(dv-u)].  (SLC2)

All assertions below are localized by a fixed smooth chart cutoff,
a smooth chi(Theta) compactly supported in (0,ell), and a compact
smooth threshold cutoff. Thus they retain precisely HST's interior
boundary convention, not unpaid sharp endpoint faces.

## SLC2. All current components except the stretched mass vanish

At a common positive observation scale the ORIGINAL-row threshold
current has horizontal push

    Hhat_a=(Id+M_H+beta e_1 tensor e_1)h_a/J_beta,
    h_a=(rho_<a,j_<a),

and vertical component -W_a/J_beta. Integrating over |a|<=L and
changing variables, RCC's exact symmetric estimate gives

    int |M_H h_a| da dt dx <=C_L int pi dt dx.         (SLC3)

ASL17 makes the right side tend to zero on the shrinking slab,
uniformly in the spatial Gaussian scale after time observation is
removed at each fixed h. The identity horizontal component has total
variation at most

    C_L int_s^(s+ell h) [mass(nu_h)+int |v|nu_h]dt
                                                       <=C_L h. (SLC4)

Evenness of the COMPLETE retained original row and its bounded second
jump moment give

    int int_R W_a da dt <=(q_2/2) int mass(nu_h)dt
                                                       <=C h.   (SLC5)

The only surviving current component is therefore

    e_1 (S_h)_#[c rho_<a dt dx] da.

The uniform actual chart/CDF convergence in ASL, tightness of the
retained marks, and the monotone change of variables in ASL19 identify
its limit. The whole current is

    T_0(y,a)=e_1 J_a(y)dy da,
    J_a(y)=ntilde_y((−infinity,a))
      =r(y_2)[D(Theta)1_(u<a)
           +lambda(e^Theta-1)Gamma((−infinity,a-u))].  (SLC6)

Threshold integration makes the cumulative indicator legitimate under
weak convergence. No convergence of products of weak moment fields is
used. The compact localization is multiplied AFTER the common
observation as in HST. All its resulting divergence terms are retained.

In particular the limiting whole current has no vertical component
and no second horizontal component. This is consistent with the
degenerate transport dX/dtheta=hV, not a representation of the original
kinetic scaling at h=0.

## SLC3. The true signed source and cutoff faces agree with that current

Original compensation gives, in normalized time, the marked source

    lambda e^theta dtheta mu_(s+h theta)(dx,dv)
                         [Gamma(dw) at v+w minus at v].

The original P row has bounded second jump moment, so its own velocity
increment over this slab tends to zero in L2. The ordinary pre-source
phase law therefore tends to mu_s uniformly in theta. Pushing the
joint marked source through the same chart gives the exact cumulative
limit

    Q_0(y,a)=lambda e^Theta r(y_2)
        [Gamma((−infinity,a-u))-1_(u<a)]dy da.         (SLC7)

Because partial_1 Theta=1 and u,r depend only on y_2,

    div T_0=partial_1 J_a=Q_0.                        (SLC8)

For a multiplier f=phi(y)chi(Theta)zeta(a), its full divergence is

    div(f T_0)=f Q_0
           +chi(Theta)zeta(a)(partial_1 phi)J_a
           +phi(y)chi'(Theta)zeta(a)J_a.             (SLC9)

The threshold-cutoff contribution vanishes here because the limiting
vertical component is zero. At finite h that term is present and is
paid by SLC5; it was not suppressed before passage to the limit.
Equation SLC9 is the limit of all four HST localization terms.

For u>a, Q_0 is nonnegative and is the downward receiving source.
For u<a, it is nonpositive and records the remaining signed balance.
The source has not disappeared merely because both base moment
equations are conservative. They constrain eta=1 and eta=v, not
compact nonlinear velocity entropies.

## SLC4. The entire compact entropy work is explicit and can persist

Define the initial cumulative entropy change

    Delta F_eta(x)=F_eta,Gamma,s(x)-F_eta,s(x).

The limit compact potential from ASL is

    c_eta(y)=D(Theta)F_eta,s(g(y_2))
         +lambda(e^Theta-1)F_eta,Gamma,s(g(y_2)).

Its first derivative is exactly

    partial_1 c_eta=lambda e^Theta Delta F_eta(g(y_2)). (SLC10)

The HST strong-potential/whole-current argument therefore yields the
following limit of the WHOLE localized compact entropy work:

    grad c_eta dot (f T_0)_horizontal
      =f(y,a) J_a(y) lambda e^Theta
                              Delta F_eta(g(y_2))dy da. (SLC11)

There is no reason for SLC11 to vanish from the displayed identities.
For example, in the algebraic frozen-position channel with incoming
velocity zero, take a nonnegative compact eta supported on a negative
part of the annulus. Then F_eta,s=0 and
F_eta,Gamma,s=(int eta(w)Gamma(dw))F_s. On a negative threshold crossed
by that annulus, both J_a and the source of J_a are positive, while
the factor in SLC10 is positive wherever F_s is positive. This example
only calibrates the explicit limiting formulas; it is not a claimed
construction of an original whole-graph stable process.

Thus even a noncritical normalized clock, a purely forward limiting
current, and exact marked receiving sources leave nonzero compact
entropy work through the mixed velocity distribution. The fixed-h
OIW argument cannot be invoked with a single limiting incoming graph.

## SLC5. Exact remaining distinction

This calculation concerns the WHOLE current, whose pair numerator is
symmetric and paid by quadratic pressure. It does not show that the
born-only physical current has a uniformly bounded normal lift in
these charts. Its asymmetric one-endpoint numerator can require a
linear gap or inverse-gap payment even when SLC3 tends to zero.

Nor does the limiting axis current identify a finite-h Smirnov cohort
with the original post-source histories. The actual future is kept
in ASL's law, but selecting its current before passage is a separate
operation. The receiving-log entropy estimate, including its exact
negative remainder and true faces, remains unresolved.
