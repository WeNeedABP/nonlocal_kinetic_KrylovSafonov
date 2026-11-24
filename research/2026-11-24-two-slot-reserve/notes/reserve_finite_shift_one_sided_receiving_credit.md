# Exact one-sided finite-shift credit in the regularized receiver

Date: 24 November 2026 UTC. Author: `/root/two_slot_reserve`.
Identifier: **FSR38**.
Status: proved scalar inequality and its constant-row Gaussian current
consequence, pending independent audit. The enhanced two-slot reserve remains
open.

## 1. Original objects and allocation

Use the exact QSE37 source
`ffc8eb9089f566b50757e9585d72eb0c371b3139`, corrected QRR37
`e978ef57c3ccae83717a14998134b4a37c7ddf36`, and BRH37
`3f6f2d6eb3dfa164570f1538d93228dfdcc96fff`.

At one fixed original prior mu, Gaussian K=K_Gamma and optimized source s,
write m=2/p, 0<p<=1/4, A=K(s^m mu), P=K mu, R=A/P,
B=K(R^(p-1)), J=K(R^p), C=s^mB, chi=B s^(m-2).
Let K0>0 be an allocated quadratic receiving penalty, distinct from the
Gaussian K and the original source-envelope coefficient k.

The exact regularized receiving relaxation is

    R_K0(z,h)=min_{x>=0}{(1-p)(J_h-J)+p B_h x^m-pC
                         -2s^(m-1)B(x-s)+K0(x-s)^2}.       (F1)

The same complete native current and same receiving square as QRR are
used. In particular, if K0=(1-eta0)k with 0<eta0<1, QRR proves

    P_Q >= c R_K0 - c k(1/eta0-1)|Delta v|^2.             (F2)

The energy debit is the original native energy, with all true marks.
Nothing below spends that debit or the observer copy again.

## 2. A scalar improvement over the free receiving source

For t>0 and a>=0 define

    F_a(t)=min_{theta>=0}
             {p t theta^m-p-2(theta-1)+a(theta-1)^2},
    T=t^(-1/(m-1)).

Then

    F_a(t)-F_0(t)
       >= a(m-1)/(m-1+a T) * (1-T)^2,      if T<=1,
       >=0,                               if T>1.       (F3)

Consequently, for every t,

    F_a(t)>=F_0(t)
             +a(m-1)/(m-1+a) * (1-T)_+^2.               (F4)

Proof: the unregularized minimizer is T. If T<=1, the regularized
minimizer theta_a is in [T,1], since its Euler equation is

    t theta_a^(m-1)+a theta_a=1+a.

On this interval the second derivative of the unregularized objective
is 2(m-1)t theta^(m-2)>=2(m-1)/T. Thus its excess above its minimum
is at least (m-1)(theta-T)^2/T. Minimize the sum of this quadratic
and a(theta-1)^2 over all real theta. The resulting value is exactly
the first line of F3. For T>1, a nonnegative penalty cannot lower the
minimum. This proves F3-F4.

The estimate is one-sided for a reason. When T>1, the regularized
minimizer can saturate near 1+1/a; a symmetric claim with a(T-1)^2
is false in general. No such false receiving-growth credit is used.

## 3. Exact constant-row disintegration

At s>0 put a=K0/chi, t=B_h/B, epsilon=1/(m-1), and
T=(B/B_h)^epsilon. F1 equals

    (1-p)(J_h-J)+C F_a(t).

Let G=R^(p-1), q=p/(1-p), and use the actual Euler conditional
rho_z(dy)=K(y-z)G(y)dy/B(z). Define

    A_h(z)=E_{rho_z}[G(Y+h)/G(Y)]^(-q).

BRH's exact disintegration gives

    int (J_h-J)dmu=int C(A_h-1)dmu.

Therefore, for the GLOBAL constant physical row,

    int R_K0(z,h)dmu
      = int C[(1-p)(A_h-1)+F_a(t)]dmu
      >= Bcal(h)+S_K0(h),                              (F5)

where Bcal is precisely BRH's nonnegative free-receiver current and

    S_K0(h)=int K0 s^2
             [(m-1)chi/((m-1)chi+K0)]
             [1-(B/B_h)^epsilon]_+^2 dmu >=0.           (F6)

One may retain the sharper denominator K0 T on the set T<=1, as
in F3. The weaker F6 is often simpler. The zero-source contribution
to S_K0 is defined to be zero. A wholly zero slot has zero current
and is omitted. General priors follow by the positive-integrand
Gaussian identities already justified in BRH.

F5 is an ADDITIVE allocation: the original free-receiver current
and the displayed new positive credit are disjoint terms in the
same scalar minimization identity. It is permissible to apply BRH
to Bcal and use S_K0 separately. This does not allocate the same
quadratic receiver square twice.

The global J disintegration in F5 must not be multiplied by an
arbitrary source-dependent physical row. It is not a sourcewise
positivity theorem for the original rough current.

## 4. Exact binary completeness makes the coefficient uniform

Assume now exact binary native labels, as in BHC38: v_i=1 on its
active prior mu_i, v_i=0 on the other class. The source maximum
principle s_i<=1/c and the original canonical equation imply

    chi_i=k(1/s_i-1)>=1.                              (F7)

If 1<=k<=c0/p and 0<K0<=k, then

    (m-1)chi_i/((m-1)chi_i+K0)
                >=1/[1+c0/(2-p)] >= c_(c0)>0.        (F8)

Thus F6 retains a uniform positive multiple of

    K0 sum_i int s_i(z)^2
              [1-(B_i(z)/B_i(z+h))^epsilon]_+^2 dmu_i. (F9)

No upper bound on chi_i is assumed. This does not remove chi_i
from the Fisher weight C_i=chi_i s_i^2; it avoids a false loss in
the literal receiving credit itself.

## 5. Comparison to an honest canonical source decrease

For each binary color i, define the canonical unit-feature extension
S_i(z) at EVERY phase by

    S_i+(B_i(z)/k)S_i^(m-1)=1.

On the old active class S_i=s_i. This extension is an analytic
comparison field; it is not a replacement for the actual native
receiver feature. The same global maximum-principle bound gives
0<S_i<=1/c, hence its response chi_i(z)>=1 everywhere.

Where differentiable, implicit differentiation in log B gives

    d[-log S_i]/d log B_i
         =1/(m-1+k/chi_i).

Under F8 this lies between c_(c0)/(m-1) and 1/(m-1).
Integrating this scalar relation between two arbitrary positive B
values is legitimate and needs no spatial differentiability. If
B_i(z+h)>=B_i(z), it follows that

    S_i(z+h)/S_i(z)
                     >=(B_i(z)/B_i(z+h))^epsilon.

If B decreases, S increases. In either case,

    s_i(z)^2[1-(B_i(z)/B_i(z+h))^epsilon]_+^2
                     >=[S_i(z)-S_i(z+h)]_+^2.        (F10)

Therefore the actual constant-row physical current, after the one
declared native-energy payment F2, controls BRH's reserve PLUS

    c K0 sum_i int mu_i(dz)int
                     [S_i(z)-S_i(z+Lw)]_+^2 nu_sigma(dw). (F11)

All stable marks are retained. F11 is an extended positive integral
until the matched application's current/law interface supplies its
finiteness. It is not an integral over a favorable annulus only.

## 6. What remains to be proved

F5-F11 extract the literal complementary shrink penalty in a form
that is uniform in the unbounded response chi. They do not prove
the desired enhanced Fisher comparison at the scale p k. A sufficient
remaining analytic statement would compare BRH's current plus F6
to (p k)^(sigma/2) kappa^(sigma-2) V_Q with a Cp kappa^sigma M
defect, for the complete binary/simplex prior and the actual law.

BHC38 shows that high-response Euler mass overwhelmingly couples
to an opposite-color base source. The next task is to charge that
cross-color Gaussian displacement to F6 or F11, retaining any
same-color noise remainder explicitly. The source-dependent rough
row, source feasibility and the literal deterministic covariance
copy remain separate obligations. No uniform regularity result or
new parameter sector is inferred here.

