# A constant-floor decision reserve absorbs the carrier amplitude cross

Date: 24 November 2026 UTC. Author: /root/current_transfer.
Identifier: **WCF38**.
Status: proved full-row auxiliary comparison; independent audit requested.
The remaining signed source-carrier rough-row current is explicit and
its enhanced covariance-copy comparison remains open.

## 1. Scope and the stronger conclusion

Use WCM38,
transfer_weighted_carrier_moreau_exact_current_and_law.md,
blob 907571e07a7901c9c772233e6f7481659d82c686. Its variational
definition, exact native current and actual-law construction are the
unchanged interface. WCC38,
transfer_weighted_carrier_cross_paid_by_response_and_gray_energy.md,
blob 2818902d018d4cfbc5318a29295fed2554b73324, is a valid weaker
intermediate estimate: it used the gray energy to make its remaining
Gaussian translation error gray-weighted. The present proof instead
allocates a constant part of the exact carrier current to that error.
It needs only the ORIGINAL native energy and leaves no additive
terminal-age error.

The QSE joint variational formula and QRC's constant-floor decision
calculation motivated the use of both Euler equations here. Their
complete source texts and hashes are recorded in WCM. The calculation
below reconstructs the new joint Bregman identity explicitly.

Fix the same prior, positive covariance, original disjoint native
fields, canonical carrier source values and parameters as WCM:

    a_i=v_i^2, a=a_0+a_1<=1, nu_i=a_i mu, nu=sum_i nu_i,
    P=K nu, A_i=K(t_i^m nu_i), R_i=A_i/P,
    m=2/p, 0<p<=1/4, k>=1, c=(k+1)/k,
    B_i=K(R_i^(p-1)), C_i=t_i^m B_i=k t_i(1-t_i),
    f_i=R_i^(1/m)=R_i^(p/2), J=K(f_0^2+f_1^2).

Assume both carrier color masses are positive, as supplied by WCM's
actual native band. Then all f_i are positive and at most one. Use
the same canonical source extension t_i on every receiving phase.
The source insertion influence is

    Phi_i=c[(1-p)J+H(t_i)], h_i=Phi_i-1>=0,
    H(t)=k[1-(2-p)t+(1-p)t^2].                       (F1)

The physical row is still the ORIGINAL one, with
0<a_floor<=q(z,w)<=b_floor and source increment evenness. The
oriented stable convention is A(v^2)=2v A v+Gamma_q(v).

## 2. An exact constant-floor joint Bregman identity

For a source carrying label i define the joint loss

    L_i(t,f)=p t^m f_i^(2-m)
                   +(1-p)sum_j f_j^2+k(1-t)^2.      (F2)

Its expectation over the old Gaussian, minimized in the source
t_i and common output vector f, is WCM's Q_car/c. The complete
source and output Euler equations are

    int K(y-z) partial_t L_i(t_i(z),f(y))dy=0,
    sum_i int nu_i(dz)K(y-z)
                              grad_f L_i(t_i(z),f(y))=0. (F3)

For any fixed oriented physical translation h=Lw, define

    I_car(h)=sum_i int nu_i(dz)[Phi_i(z+h)-Phi_i(z)],
    D_f(h)=int P(y)|f(y+h)-f(y)|^2dy,
    E_M(h)=c k sum_i int nu_i(dz)|t_i(z+h)-t_i(z)|^2.

Translation of the output variable in the receiving influence gives
the EXACT identity

    I_car(h)=c sum_i int nu_i(dz)K(y-z)dy
       D_(L_i)((t_i(z+h),f(y+h));(t_i(z),f(y))).       (F4)

Indeed the raw loss difference is exactly I_car/c. Its source-linear
part integrates to zero by the first equation F3, since Delta t_i
depends only on z. Its output-linear part integrates to zero by the
second equation, since Delta f depends only on y. This reassignment
is used only for a constant source row; it is not valid with an
arbitrary q(z,w) inside the source integral.

The Euler linear terms in F4 are legitimate integrals. The source
absolute contribution is bounded using
2t_i^(m-1)B_i=2k(1-t_i). For the output negative term, integrating
over the tagged source gives exactly

    p(m-2)A_i f_i^(1-m)=2(1-p)P f_i.

Both are integrable against bounded Delta t_i or Delta f_i. The
receiving matched loss has bounded influence Phi_i. Thus F4 does
not cancel separately undefined quantities.

The monomial p t^m f_i^(2-m) is jointly convex for m>2. For t>0,
f_i>0 its Hessian has positive diagonal entries and determinant
proportional to m(m-2)t^(2m-2)f_i^(2-2m)>0; continuity handles
t=0. The quadratic terms in F2 therefore give

    D_(L_i)((t',f');(t,f))
                   >=(1-p)|f'-f|^2+k|t'-t|^2.

Consequently, for every oriented h and 0<theta<1,

    I_car(h)-theta E_M(h)
             >=c(1-p)D_f(h)+(1-theta)E_M(h).         (F5)

This is a global same-prior identity after integrating the original
tagged source. No auxiliary physical carrier law is asserted.

## 3. The output reserve controls the common backprojection

Because 0<=f_j<=1,

    |sum_j[f_j(y+h)^2-f_j(y)^2]|^2
                                      <=8|f(y+h)-f(y)|^2.

Output translation in J=K(sum f_j^2), followed by Jensen, gives

    |Delta_h J(z)|^2
          <=8 int K(y-z)|f(y+h)-f(y)|^2dy.

Multiply by the ACTUAL carrier nu and integrate:

    D_J(h):=int nu(dz)|Delta_h J(z)|^2<=8D_f(h).     (F6)

The measure here is nu=a mu, not the full original mu. The exact
carrier factor is the reason a fixed constant floor can absorb
the amplitude cross without any gray age clock.

All quantities may be integrated over every stable mark. The
canonical values are smooth on the fixed source compact and
positive covariance band; large increments are bounded. Formula
F4 is nonnegative, and F5 bounds D_f and E_M by its matched
constant-floor current. Finite symmetric annuli followed by the
nonnegative limit give the same full-tail statement when preferred.
In particular no exponential Gaussian ratio is integrated against
the stable tail.

## 4. Bound the two pieces of the actual amplitude cross

WCM's complete native gap current is

    P_Z=sum_i a_i Delta Phi_i+C_amp
                               +sum_i h_i'(Delta v_i)^2,
    C_amp=2sum_i v_i Delta v_i Delta Phi_i.           (F7)

Since |H'(t)|<=2k on [0,1], its response part satisfies, pointwise,

    |2c sum_i v_i Delta v_i Delta H(t_i)|
       <=theta c k sum_i a_i(Delta t_i)^2
                           +(4c k/theta)sum_i(Delta v_i)^2. (F8)

Only the declared fraction theta of the actual Moreau square is
spent here. Write E_v=sum_i(Delta v_i)^2. The common-J part has
the simpler bound

    2c(1-p)(v dot Delta v)Delta J
         >=-c(1-p)k E_v-[c(1-p)/k]a(Delta J)^2.     (F9)

This is Cauchy followed by 2xy<=k x^2+y^2/k, using |v|^2=a.
It requires no derivative estimate for Phi_i, no gray transform,
and no smallness of the native amplitudes.

For q<=b_floor, F7-F9 imply

    int q P_Z dmu dnu_sigma
          +C_theta k int sum_i Gamma_q(v_i)dmu
      >=I_car,q-theta E_M,q+E_native,recv
                      -[c(1-p)b_floor/k]D_J,        (F10)

where all displayed stable integrals use the full mark space and

    I_car,q=int q sum_i a_i Delta Phi_i dmu dnu_sigma,
    E_M,q=c k int q sum_i a_i(Delta t_i)^2 dmu dnu_sigma,
    E_native,recv=int q sum_i h_i'(Delta v_i)^2 dmu dnu_sigma>=0,
    D_J=int D_J(Lw)nu_sigma(dw), D_f=int D_f(Lw)nu_sigma(dw).

One can take C_theta=8/theta+2, since c<=2 and k>=1.

## 5. Allocate a genuine constant part of the original row

Choose 0<a_0<a_floor and write

    q=q_1+a_0, q_1=q-a_0>=a_floor-a_0>0.

The row q_1 is an ALGEBRAIC allocation only. It is not substituted
for q in the original source constraints, actual law, source budget
or covariance derivative. All those still belong to q.

Apply F5 to the constant a_0 part and F6 to the debit in F10.
If

    k>=16 b_floor/a_0,                               (F11)

then

    a_0[I_car,1-theta E_M,1]
                      -[c(1-p)b_floor/k]D_J
       >=(a_0/2)c(1-p)D_f+(1-theta)a_0 E_M,1.       (F12)

Here the subscript 1 denotes unit constant row. Thus half of the
allocated output decision square remains after absorption, as
does its full unspent fraction of the Moreau square.

For reference, the exact tagged-carrier source decomposition is

    Delta Phi_i=c(S_i+E_i)+c k(Delta t_i)^2,
    S_i=(1-p)Delta J+(2-p)C_i[1-(B_i/B_i')^(1/(m-1))],
    E_i=p B_i' D_m(t_i',t_i(B_i/B_i')^(1/(m-1)))>=0. (F13)

Combining F10-F13 proves the full-row comparison

    int q P_Z dmu dnu_sigma
       +C_theta k int sum_i Gamma_q(v_i)dmu
      >=c int q_1 sum_i a_i S_i dmu dnu_sigma
         +c int q_1 sum_i a_i E_i dmu dnu_sigma
         +(1-theta)E_M,q
         +(a_0/2)c(1-p)D_f+E_native,recv.             (F14)

Every term is evaluated at the same old prior, source fields,
source optimum and covariance. There is NO additive error term
in F14. In particular there is no G/(T-t) debit to integrate.

The q_1-weighted S_i term is signed and remains exact. It cannot
be replaced by its value at the row lower endpoint. Its source
reassignment covariance is one of the remaining research gates.
Only the q_1 portion of E_i is retained in F14: the a_0 portion of
the complete carrier current was allocated through the joint
Bregman identity, so it cannot also be claimed as a separate unused
E_i reserve. A fraction (1-theta) of the FULL-q Moreau square does
remain, as the algebra in F12 shows.

For the simple choice a_0=a_floor/2, condition F11 is
k>=32 b_floor/a_floor. It is a structural large-k threshold, not
a small-p loss. One can subsequently reserve part of q_1's positive
constant background for BRH, provided the remaining signed
rough-row term and each allocated square are still recorded once.

## 6. Original native history cost and precise remaining obligation

On WCM's own actual source-feasible law, the original native
square ledger of GEL gives

    int_dt int sum_i Gamma_q(v_i)dmu<=G0+2D,
    D=M int F,

with the honest entrance gray defect G0. Hence the entire added
history debit in F14 is at most C_theta k(G0+2D). WCM's material
term has the independent bound -Ck D plus its retained nonnegative
original curvature and chain-birth contributions. No gray material
term, entropy logarithm or extra covariance copy is present.

If G0+D<=CM/H, the two costs are O(M k/H). They vanish whenever
k=p^(-a), H=p^(-b) with a<b. Unlike the weaker WCC error estimate,
F14 imposes no threshold a>beta/(1+beta). Its endpoint and actual-law
scope remain exactly those of WCM.

The unresolved comparison is now explicit: for the actual WCM law,
control the signed source-carrier S_i term under q_1, together with
its retained power surplus, Moreau square and output reserve,
against the SINGLE covariance copy of WCM. F14 has not supplied
an enhanced p k reserve or removed the rough-row covariance by
optimality. The original physical row is raw-optimal for
Psi=sum_i v_i^2 Phi_i under the original native source constraints;
that fact is not the same as unconstrained carrier-current
optimality. A proof at this remaining step must use the exact
feasible comparison or retain its source-price debit.
