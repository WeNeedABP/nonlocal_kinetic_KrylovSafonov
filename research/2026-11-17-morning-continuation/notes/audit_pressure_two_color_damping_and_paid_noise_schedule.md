# Two-color projected pressure paid by retained damping along a shrinking-noise path

Date: 2026-11-17 UTC. Author: `/root/audit_pressure`.
Identifier: **PJD27**, version 1.
Status: complete same-law auxiliary proof; separate audit requested.

The original immutable-color structure pays the projected pressure by
risk and actual feature work, with an explicit observation-width factor.
Combining that estimate with SSC's exact Student scale production gives
a finite-time shrinking-noise path with a bounded PHYSICAL risk clock.
The exact Student tail-margin cost remains. It is polynomial in the final
width and still does not close PFF's coarse/fine interface or the target.

## 1. Fixed full law, projected observation, and actual work

Use the full D-dimensional ordinary natural law and projected observation
of PPC27. Keep all actual receiving marks and canonical drift. Let P be
an m-by-D matrix with `PP^T=Id_m`, set `W_v=PV`, and observe

    Y=PX+epsilon Z_m,
    k_epsilon(r)=c_(m,beta) epsilon^(beta-m)
                              (epsilon^2+|r|^2)^(-beta/2),
    beta>m, nu=beta-m>0.

The letter nu here is the Student tail margin, not a population measure.
The actual immutable bit I is ORIGINAL and birth-measurable. Its original
velocity receiver is eta_D independently of `(I,X_birth)`, and PX_birth
is compact. Work on a fixed positive elapsed-time strip. Choose ONE
finite exponent p_*>=4 and ONE fixed ambient dimension satisfying

    beta+p_*<D+2sigma.                              (PJD1)

Neither varies with epsilon or the native defect. PPC supplies the
every-output and original-color covariance floor, so the exact zero-ridge
fit is legal at every fixed positive epsilon:

    p=E_y I, r=p(1-p), mu=E_y W_v, A=W_v-mu,
    Sigma=E_y[A tensor A], b=Sigma^(-1)E_y[(I-p)A],
    F=p+b dot A, e=I-F,
    R_y=E_y e^2, R=int m_Y R_y,
    H(y)=E_y[e A tensor A],
    Pcal=int m_Y tr(H Sigma^(-1)H^T),
    T=2 int m_Y H:grad_y b.

Let the actual full feature work and its conditional density be

    J=E[b(Y)^T P Gamma_Q(V)P^T b(Y)],
    j(y)=E_y[b^T P Gamma_Q(V)P^T b].

The complete row contains its genuine rate-a_* eta_D reset. Its projected
receiver has covariance `C_eta=P Cov_eta_D(V)P^T`, strictly positive and
finite. Define the STRUCTURAL constant

    c_reset=a_* lambda_min(C_eta)>0.                (PJD2)

The exact reset bracket is
`a_*[C_eta+(PV) tensor(PV)]`. Therefore the FULL work satisfies

    j(y)>=c_reset |b(y)|^2.                        (PJD3)

This is a lower bound using an existing component of Q. No extra reset
is added, and its contribution will be spent only once in the ledger.

## 2. Conditional moments and exact binary residual

PPC's high-moment estimate followed by conditional Lyapunov gives, for
each normalized original color and every output,

    E_i[<W_v>^2|Y=y]<=C epsilon^(-2beta/p_*)=:M_2,
    E_i[<W_v>^4|Y=y]<=C epsilon^(-4beta/p_*)=:M_4.  (PJD4)

These constants have no inverse original-color mass. They use the full
actual path and the observed dimension m, not a projected natural law.

For 0<p<1 write

    mu_i=E_y[W_v|I=i], a_I=W_v-mu_I,
    Delta=mu_1-mu_0,
    W=(1-p)Sigma_0+p Sigma_1,
    tau=(1+r Delta^T W^(-1)Delta)^(-1).

The exact original-color regression identities are

    Sigma=W+r Delta tensor Delta,
    b=r tau W^(-1)Delta,
    R_y=r tau,
    e=tau(I-p)-b dot a_I.                          (PJD5)

The cases p=0,1 have zero residual and cause no division. In particular
`0<tau<=1`, and `tau^2 r<=R_y`.

Conditional centering and PJD4 give

    E_i|A|^2<=C M_2,
    E|a_I|^4+E|A|^4<=C M_4.                       (PJD6)

All expectations in the second display are at the same output y.

## 3. Projected pressure uses no inverse covariance loss

For ANY square-integrable scalar Z, conditional affine Bessel gives

    E_y[Z A]^T Sigma^(-1)E_y[Z A]<=E_y Z^2.        (PJD7)

No mean-zero condition on Z is required; A itself is centered. Split
the pressure using PJD5:

    H=H_0-H_1,
    H_0=E_y[tau(I-p) A tensor A],
    H_1=E_y[(b dot a_I) A tensor A].

Apply PJD7 to each row, using respectively
`Z_j=tau(I-p)A_j` and `Z_j=(b dot a_I)A_j`, then use
`|H_0-H_1|_(Sigma^-1)^2<=2|H_0|_(Sigma^-1)^2+2|H_1|_(Sigma^-1)^2`.
The result is

    Pcal_y<=2 tau^2 E_y[(I-p)^2|A|^2]
                         +2E_y[(b dot a_I)^2|A|^2].          (PJD8)

The first expectation is EXACTLY

    E_y[(I-p)^2|A|^2]
      =r[p E_0|A|^2+(1-p)E_1|A|^2].

Thus its contribution is at most C M_2 R_y. For the second, conditional
Cauchy--Schwarz and PJD6 give

    E_y[(b dot a_I)^2|A|^2]
       <=|b|^2 sqrt(E_y|a_I|^4 E_y|A|^4)
       <=C M_4 |b|^2<=C M_4 j(y)/c_reset.

Therefore

    BOX: Pcal<=A_epsilon R+B_epsilon J,
    A_epsilon=C_2 epsilon^(-2beta/p_*),
    B_epsilon=(C_4/c_reset)epsilon^(-4beta/p_*).     (PJD9)

There is NO factor Phi_sigma(epsilon)^(-1) in this payment. PPC's
covariance floor remains necessary for the fixed-scale fit and its
exact ledger, but Bessel avoids using its inverse in PJD9.

The same proof also bounds `E[e^2|A|^2]` by the right side, with adjusted
constants, because the binary residual square is bounded by the two
squares in PJD8. This is an ORIGINAL-BINARY, per-color-fourth-moment
statement with explicit epsilon cost. It is not the generic live-field
inequality excluded by OAF/ORD, and it makes no future-conditioned color
substitution.

## 4. Exact Student production for this projected observation

Put `z=-log epsilon` and retain

    chi=epsilon^2/(epsilon^2+|Y-PX|^2),
    L=E[e^2 chi], L2=E[e^2 chi^2].

At fixed physical law the Student score is

    partial_z log k_epsilon=-nu+beta chi.

The affine envelope and normal equations therefore give

    partial_z R=-nu R+beta L.                      (PJD10)

The spatial score projection similarly gives

    E|grad_y F|^2
       <=(beta^2/epsilon^2)(L-L2),
    |T|<=2(beta/epsilon)sqrt(Pcal(L-L2)).           (PJD11)

These are SSC's identities with latent position PX and feature PV.
They depend only on the observation kernel and conditional affine
normal equations. Physical transport uses `(PX)'=PV`, as proved in PPC;
no hidden-coordinate derivative is introduced.

For a differentiable path with z'>0, the complete immutable ordinary
ledger, including the full collision, is consequently

    -dR/dt<=(2C_L+nu z')R
             +[beta/(epsilon^2 z')]Pcal-J/2-beta z'L2.       (PJD12)

This is SSC's Young estimate after retaining BOTH its negative noise
term and ZAF/PPC's actual physical damping.

## 5. An explicit paid shrinking-noise schedule

Enlarge one structural constant B_0 so that for all epsilon<=1,

    B_epsilon<=B_0 epsilon^(-eta),
    A_epsilon<=B_0 epsilon^(-eta),
    eta=4beta/p_*.

Write `Bbar_epsilon=B_0 epsilon^(-eta)` and choose

    z'=4 beta Bbar_epsilon/epsilon^2
       =K epsilon^(-gamma),
    K=4 beta B_0, gamma=2+eta.                     (PJD13)

Then the Pcal payment in PJD12 costs at most R/4+J/4. In particular

    BOX: -dR/dt <=(C_phys+nu z')R-J/4-beta z'L2,
    C_phys=2C_L+1/4.                              (PJD14)

The PHYSICAL clock C_phys is independent of the observation width.
The schedule has spent only one quarter of the available J/2. The
remaining J/4 and the entire displayed L2 term are still favorable.

The schedule is explicit. Starting with epsilon(t_0)=epsilon_0,

    epsilon(t)^gamma=epsilon_0^gamma-gamma K(t-t_0). (PJD15)

For any positive endpoint epsilon_1<epsilon_0 it reaches that endpoint at

    t_1-t_0=(epsilon_0^gamma-epsilon_1^gamma)/(gamma K).

Choose the start and structural constants so the complete interval lies
within the fixed buffered physical strip. Increasing K only strengthens
the absorption and shortens the interval. The limiting time at which the
formula would reach zero is finite, but the theorem is applied only at
positive endpoints. No uniform zero-noise current limit is asserted.

Multiplying PJD14 by its integrating factor gives the retained estimate

    exp(C_phys(t_1-t_0)+nu(z_1-z_0))R(t_1)
       >=R(t_0)+int_(t_0)^(t_1)
          exp(C_phys(t-t_0)+nu(z(t)-z_0))
                           [J(t)/4+beta z'(t)L2(t)]dt.       (PJD16)

In particular

    R(t_1)>=exp(-C_phys(t_1-t_0))
                          (epsilon_1/epsilon_0)^nu R(t_0).  (PJD17)

All signs follow from the complete same-law ledger. The output-dependent
optimizer is always the current one along the path.

## 6. Exact remaining obstruction

PJD replaces an exponential inverse-width physical Gronwall loss by
a bounded physical clock PLUS the exact Student observation cost
`nu log(epsilon_0/epsilon_1)`. The latter is real: SSC proves its
bare observation exponent sharp at a genuine product birth.

At fixed nu>0 and polynomial final noise in the native defect, PJD17
gives a polynomial lower face. PFF supplies only a logarithmic averaged
or selected fine upper face. Those estimates are compatible; they do
not prove communication. CCA's direct compact-core lower face already
has the same Student-tail power. The new content here is payment of the
actual joint pressure by retained damping along an exact physical path,
with the full favorable work and scale terms visible.

Letting nu decrease with the defect would change the profile and its
classifier constants; SSC's exact tail calculation shows why simply
discarding those constants does not close the gap. A varying profile
also has an additional observation derivative. No such term is paid here.

This is an ordinary original cohort. For a genuine renewal population,
the literal current-optimizer source/refit term must still be included,
and the same conditional original-color moment hypotheses must be
proved for that population. A recent prior is not substituted here.

The native decoder/face bridge for PPC's partial observation also remains
a separate requirement. PJD does not infer it from a target dimension
lift or project a transformed process to a lower-dimensional one.

## Sources and provenance

- PPC27 v1, `root_partial_position_observation_and_projected_color_pressure.md`, blob `ceb96e2862ca84afb144935e06228a8e17aaa501`: actual projected covariance, original-color conditional moments, and exact full-law partial-observation ledger. Complete source read.
- SSC27 v1, `joint_current_student_scale_and_projected_pressure.md`, blob `7f2a7d1cf6e1cb03c7d0df73693e9423e7c9ed90`: Student scale envelope, localized score production, projected pressure, and the exact combined ledger. Complete source read.
- OCL27 v1, `7417a4a8ebde2ba4b9e402d8b987d89401b688bc`: exact binary residual decomposition.
- NML v2, `4e3c82f3e99140dcb5623cce6f500514d923e758`, and MAL26 v2, `339fb2fb8f461747a991a78c011f0af2b1660066`: full-law moments, fixed rebuild, and fixed-scale legality through PPC.
- ZAF26 v2, `d2c5c15fb8a85feff665ae64adb598835bb55ad9`, and NVR26 v2, `root_covariance_normalized_velocity_regression_and_exact_pressure_gate.md`, blob `3201ef28484914371134c38004d526e36dec8ffa`: complete immutable collision and actual reset bracket lower bound.

The author first proposed a weaker estimate with an inverse covariance
factor. The rowwise conditional Bessel reconstruction above removes that
factor before any estimate of the physical schedule. Root requested
explicit reset constants and physical-time integration. The joint_current
worker supplied SSC and confirmed it was not already deriving this
payment. No independent audit of this new proof is claimed in its header.
