# The rough-row remainder after the positive analytic source decomposition

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **RCD37**.
Status: exact same-prior finite-current identity, with the true receiving
surpluses retained. No vanishing bound on the remaining row covariance
is proved.

## 1. Sources and purpose

Use GBF37, `challenge_effective_height_gaussian_bridge_fisher.md`,
exact `5dbd13c471136738fe1439a6da5b4061959399d9`, audited at
`0679d6fd79ca4ca02fbd9bacde227825ab75d37c`; GMS37,
`potential_gaussian_mean_sharpening_and_actual_receiver_excess.md`,
exact `6f0eb981f1b7ba3c1fdb9c21ef385a3876acd494`; and BRH37,
`root_reverse_holder_uniform_relaxed_gaussian_reserve.md`, exact
`3f6f2d6eb3dfa164570f1538d93228dfdcc96fff`, independently audited at
`b86170073b4fb72033fa2e21451333051ef418ba`.

BRH proves the uniform finite-p constant-row reserve. Its positive
source disintegration uses an analytic reassignment of the base incoming
mass to the old colored Euler source. A variable physical row cannot be
inserted into that reassignment without a remainder. The identity below
specifies that remainder and keeps the actual receiving caps available.

## 2. One original field, one Gaussian, one row

At one fixed calendar slice, let mu be the original finite prior,
K=K_Gamma its actual Gaussian observer, and u(z) in [0,1] the original
active cap. Fix c>=2, 0<p<=1/4, k=c/p, and an optional intrinsic floor
e>=0. Define

    m=2/p, g=u^k+e, Z=g^(p/2), nu=g mu,
    P=K mu, A=K nu, R=A/P, f=R^(p/2),
    a=R^(p-1), B=K a, J=K(R^p), epsilon=p/(2-p).       (R1)

A zero unfloored slot is omitted. In every other case R is positive.
The loss is F(Z,f)=p Z^m f^(2-m)+(1-p)f^2, with subtraction e^p
in the original intrinsic-floor objective. This constant subtraction
has no physical current.

For an oriented physical mark w write h=Lw, u'=u(z+h), Z'=Z(u'),
B_h(z)=B(z+h), J_h(z)=J(z+h). Let q(z,w) be any bounded nonnegative
original row, even in w. Nothing below declares q to be a posterior
row or replaces its raw optimizer. All quantities use the same mu.

The exact original oriented raw coefficient is

    A_raw(z,h)=(1-p)(J_h-J)
                     +p[g(z+h)B_h-g(z)B].              (R2)

Indeed the old full source test is `(1-p)J+p gB-e^p`. The complete
original field-linear subtraction gives

    P_orig(z,h)=A_raw(z,h)
                      -kp u(z)^(k-1)B(z)[u'-u].        (R3)

For the native height H(1-u), its material coefficient is
`kp u^(k-1)B/H`, exactly the original one. The actual forcing,
full-J allowance, and signed selected capacity are not dropped or
redefined by R3; R3 isolates the partial convex physical completion
to which those terms are added in the existing current identity.

## 3. Keep both positive true-receiver surpluses

Let D_Z(u',u)=Z(u')-Z(u)-Z'(u)(u'-u), where Z'(u) here denotes
the derivative of the scalar map, not the receiving value. It is
nonnegative because c>=2 makes the original effective-height map convex.
To avoid a derivative/receiver ambiguity below write `dot_Z(u)` for
that derivative. Put

    Z_star=Z(z)[B(z)/B_h(z)]^(1/(m-1)),
    D_m(x,y)=x^m-y^m-m y^(m-1)(x-y).                   (R4)

Direct minimization of the already output-integrated partial loss yields
the EXACT identity

    P_orig(z,h)=S(z,h)+E_rec(z,h)+E_map(z,h),
    S=(1-p)(J_h-J)
          +(2-p)gB[1-(B/B_h)^epsilon],
    E_rec=p B_h D_m(Z',Z_star)>=0,
    E_map=2 Z^(m-1) B [Z'-Z-dot_Z(u)(u'-u)]>=0.         (R5)

The derivative identity `2Z^(m-1)dot_Z=kp u^(k-1)` checks the
source coefficient. R5 is valid for every mean-changing branch and
every original receiving cap, including a true floor or upper cap.
No receiver was refitted in E_rec. For m>=2 one may also retain the
weaker lower bound

    E_rec>=p B_h (Z'^(m/2)-Z_star^(m/2))^2.             (R6)

This is the actual pre-smoothing receiving square from GMS; it is
not a square of a posterior-replaced height. The inequalities in R5
are used only after the equality and these surplus terms have been
recorded.

## 4. BRH's positive source quantity and its exact reassignment defect

Let q_pow=p/(1-p), and define the actual analytic output law

    rho_z(dy)=K(y-z)a(y)dy/B(z),
    A_h^an(z)=E_(rho_z)[a(Y+h)/a(Y)]^(-q_pow),
    T_h^an(z)=[B(z)/B_h(z)]^epsilon,
    j_h(z)=1+(1-p)A_h^an(z)-(2-p)T_h^an(z).             (R7)

As proved directly in BRH, j_h>=0 at every source: Jensen gives
`A_h^an>=(T_h^an)^((2-p)/(1-p))`, and weighted arithmetic-geometric
mean finishes the inequality. Its unweighted source integral is the
actual relaxed current Bcal(h).

For the same original physical row define its two observed averages

    qbar_base(y,w)=K(q(.,w)mu)(y)/P(y),
    qbar_color(y,w)=K(q(.,w)nu)(y)/A(y).                (R8)

Then the exact rough-row identity is

    int q(z,w) S(z,h)mu(dz)
       =int q(z,w)B(z)j_h(z)nu(dz)+D_q(h),

    D_q(h)=(1-p)int P(y)[R(y+h)^p-R(y)^p]
                         [qbar_base(y,w)-qbar_color(y,w)]dy. (R9)

For verification, the old base, old colored, shifted base and
analytically reassigned shifted masses are respectively

    int P R^p qbar_base,
    int P R^p qbar_color,
    int P R_h^p qbar_base,
    int P R_h^p qbar_color.

Substitution in R5 and R7 gives R9 term by term. Thus the signed
remainder is precisely the difference between the true base row and
the colored posterior row in the incoming mass, with its old value
subtracted. No material derivative or raw source constraint has been
used to change the objective.

## 5. Actual posterior-pair form and even marks

Let pi_y be the original base posterior and chi_y the original colored
posterior. Their independent conditional pair at the SAME output gives

    qbar_base-qbar_color
          =E_(pi_y tensor chi_y)[q(z_0,w)-q(z_1,w)].    (R10)

Consequently, for the actual finite measure

    Pi(dy,dz_0,dz_1)=P(y)R(y)^p dy pi_y(dz_0)chi_y(dz_1),

R9 equals

    (1-p)int [(R(y+h)/R(y))^p-1]
                          [q(z_0,w)-q(z_1,w)]dPi.     (R11)

This is an exact analytic same-slice pair, not a pair dynamics or an
independently propagated posterior history. Its amplification is the
original Euler weight P R^p. It cannot be replaced by an unweighted
own-height or position law.

Since q is even in w, the paired defect is

    D_q(h)+D_q(-h)
       =(1-p)int P delta_h^2(R^p)
                               (qbar_base-qbar_color). (R12)

The linear small-mark term cancels here. Merely bounding the row
difference by its contrast does not yield a vanishing stable clock;
the remaining paired second difference and its actual weights matter.

## 6. Allocation of the now-proved constant floor

Suppose q>=a_floor>0 on all physical marks. Equations R5 and R9 give
on every finite symmetric annulus the exact lower decomposition

    int q P_orig dmu
      =a_floor Bcal(h)
        +int (q-a_floor)B j_h dnu
        +D_q(h)+int q(E_rec+E_map)dmu.                 (R13)

The second and fourth terms are nonnegative. The first is precisely
the BRH relaxed constant floor, without a second spending of either
receiving surplus. Its full stable integral supplies

    c a_floor p^(sigma/2)kappa^(sigma-2)V_L
       -C a_floor p^(1+sigma/2)kappa^sigma G_max^p mu(1).

To pass an individual signed term in R13 to all marks, use the
application's existing combined-current integrability, or retain the
finite-annulus identity until the combined limit is justified. The
nonnegative BRH part itself has an unambiguous extended full integral.
This note does not split infinite raw positive terms from an opposing
infinite tangent term.

The actual row selector still optimizes its original paired raw R2
subject to its original scalar curvature constraint. KHG's raw gain,
the signed capacity term, the full-J allowance, and the receiving
surplus in R5 are possible resources for D_q. None has yet been
identified with a uniform `o(p^(sigma/2))` payment of R9.

SPO's selected p log(1/p) calibration remains consistent with R13.
Naively enlarging its sheet separation to p^(-1/2) requires a new
check: an outer own-color posterior then has an exponentially small
minimum, so its shifted colored raw test is no longer uniformly Cp.
Suppressing the resulting positive raw marks requires genuine receiving
height curvature and changes the full-J source capacity. Neither that
critical extension nor a native counterexample follows from SPO.

This exact covariance interface makes the remaining mathematical
obligation concrete while preserving the original caps, source price,
positive floor, and raw optimizing history.
