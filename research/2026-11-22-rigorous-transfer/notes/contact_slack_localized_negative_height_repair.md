# Slater slack localizes the adverse height-constraint repair

Date: 22 November 2026. Author: /root/contact_envelope.
Identifier: **NLR35**.
Status: proved quantitative constrained-current lower bound. Independent
audit requested. No uniform terminal-clock or target conclusion.

## 1. Exact setting

Use the complete, audited NCA35 source
communication_negative_height_mark_alignment_and_selector_repair.md,
exact **616db0c2580d130098cb78f1ee33dc29e02be3eb**,
and SLO35, exact **4ffe43a1adbaaf37816e643bd8aa0240c35c258b**.
Their full sources were read. All notation below refers to the ACTUAL
old Gaussian decision, caps, receiving values and raw current.

At one source z let i be active, D=f_i(z)<H, and let

    d(w)=delta_w^2 f_i(z),  A(w)=delta_w^2 Psi(z),
    Q=b-a,  m(dw)=nu(dw)/2.

The controlled annulus E is finite and symmetric. The row is the
full constant a outside E, with a<=q<=b inside. The inactive height
constraint is automatic. Assume the original annular reference row
has source at most C, while the admissible source allowance is C+eta,
eta>0, with the same full curvature reserve. Thus the minimal-height
row q_min has slack at least eta in the active constraint.

For definiteness choose q_min=a on d>0, b on d<0, and the raw
objective-maximizing endpoint on d=0, as in current NCA.

The cap nonnegativity gives the elementary but useful full-receiver
bound

    d(w)<0  ==>  |d(w)|<=2D.                                (L1)

No bound on native derivatives is used in L1.

## 2. A feasible row that repairs only small conflicting marks

Let C_nu be the structural constant such that

    int_(|w|>r) nu(dw)=C_nu r^(-sigma).

If D>0, set

    r_D=(C_nu Q D/eta)^(1/sigma).                            (L2)

Modify q_min only on

    {w in E: d(w)<0, A(w)<0, |w|>r_D},

replacing b there by a. Its increase in the active height action is
at most

    Q int_(|w|>r_D,d<0) |d| m(dw)
       <=Q D int_(|w|>r_D)nu(dw)=eta.                        (L3)

It is therefore feasible. The row remains even. The entire full
outside stable row is unchanged.

If D=0 there are no negative-height-curvature marks at all; take the
same conclusion with r_D=0. Testing the constrained optimum against
this explicit feasible row gives

    V_E >= a int_E A dm
              -Q int_(E, d<0, |w|<=r_D) A_- dm.              (L4)

Positive excess contributions, including those on d=0, were merely
dropped. Thus there is NO adverse repair cost at an exact zero-height
source. This is stronger than a generic estimate using only the
total curvature budget.

## 3. A prior-uniform Gaussian estimate of the remaining cost

Write kappa=||Gamma^(-1/2)J||, where Jw=(0,w) in physical phase.
For NCA's bounded old tests,

    phi_0=K^*exp(theta),  phi_1=K^*exp(-theta),
    |theta|<=B/2,

the L^1 bounds for the first and second derivatives of a Gaussian
give, uniformly in the prior and source,

    |Delta_w phi_l|<=C_B min(1,kappa|w|),
    |delta_w^2 phi_l|<=C_B min(1,kappa^2|w|^2).               (L5)

For example integrate the directional Gaussian derivative along the
translation segment; after whitening, its L^1 norm is bounded by a
constant times |Gamma^(-1/2)Jw|. Applying the second directional
derivative gives the paired estimate. The trivial bounded-test
estimate supplies the other branch of each minimum.

NCA retains

    A>=|b_i||d|+c_R S+D_R  on d<0,
    D_R=sum_l g_l delta^2 phi_l
                 -(R-1)^(-1)sum_(l,s)|Delta_s phi_l|^2.

Consequently

    A_-<= (D_R)_-
       <= C_(B,R) min(1,kappa^2|w|^2)   on d<0.             (L6)

This is a bound for the literal decision term, not for a refitted
posterior or an immutable-label replacement. Integrating it in L4,

    V_E >= a int_E A dm
       -C_(B,R,d,sigma) Q kappa^sigma
                         min{1,(kappa r_D)^(2-sigma)}.       (L7)

Indeed split the radial integral at kappa^(-1):

    int_(|w|<=r) min(1,kappa^2|w|^2)nu(dw)
       <=C kappa^sigma min{1,(kappa r)^(2-sigma)}.

Equivalently the loss in L7 is at most

    C Q kappa^sigma
       min{1,[C_nu Q kappa^sigma D/eta]^((2-sigma)/sigma)}.    (L8)

Adding the unchanged outside contribution retains a times the FULL
raw stable current. The annulus restriction only reduces the error.
At a source with both caps inactive, the constant-a row is feasible
and no repair error is needed.

The constants do not depend on any native derivative, the prior,
the annular inner radius, or the cap height except through the
fixed parameters B,R and the displayed D/eta.

## 4. The actual terminal-integrated objective

Use TIO35, exact **8b88649b246bf7942c5861a6a5e24dd00474283e**.
The weights

    W_T=omega(T)(T-t)^(-gamma)chi_delta(F(t,T;mu))

are nonnegative and fixed at the source/prior. The receiving
exponential remainders and d are common to all terminal observations.
Averaging NCA's inequality therefore shows, on d<0,

    bar A_- <= int_(T>t) W_T (D_(R,T))_- dT.                 (L9)

The explicit repair above is now performed on the conflicting set
for bar A. Its height cost L3 is unchanged, so it is ONE feasible row
for the averaged objective.

For any epsilon>0, separate terminal ages T-t>=epsilon and
0<T-t<epsilon. On the first region apply L7 before integrating T.
On the second use the uniform raw bound |A_T|<=4C_Psi from TIO.
The actual averaged optimal value obeys

    bar V_E >= a int_E bar A dm
      -C Q int_(T-t>=epsilon) omega(T)(T-t)^(-gamma)
            kappa_(t,T)^sigma
              min{1,[C_nu Q kappa_(t,T)^sigma D/eta]^
                                          ((2-sigma)/sigma)} dT
      -4 C_Psi Q m(E) ||omega||_infinity
                             epsilon^(1-gamma)/(1-gamma).   (L10)

One may retain chi_delta in the first term for a sharper bound;
it was dropped only because it lies between zero and one.
L10 uses the SAME source and prior, and the SAME common feasible
row for the terminal average. No terminal-dependent row selection
has occurred. The last term is finite-annular; it is not asserted
uniform as the annulus is exhausted toward zero.

## 5. Exact remaining limitation

For a deterministic kinetic covariance,
kappa_(t,T)^sigma is comparable to (T-t)^(-1).
L8 gives a subcritical small-mark loss when
kappa^sigma D/eta is small, but still permits the critical inverse-age
loss on sufficiently fine ages. It does not by itself provide the
relative current or future-history debit required by HAC.

Increasing the source allowance eta also does NOT automatically
make L8 small on the actual law. Its own height ledger only guarantees

    E D(t)<=E D(0)+int_0^t(C+eta)ds,

so E[D/eta] can remain of order t. A separate improvement of that
history, or a cancellation in the full integrated decision current,
would be required. The positive result is the exact sourcewise
localization of adverse constraint repair to the velocity scale
(D/eta)^(1/sigma), and the resulting literal current estimates
L7--L10.

This source was preserved through the GitHub blob API during the
observed local execution-environment outage. No local save, branch
update, or complete mathematical resolution is claimed.
