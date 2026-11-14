# Source generator work and the exact spatial-field substitution

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **FST**, version 1.
Status: exact source-interface ledger and a full-stable face diagnostic.
Independent audit requested. No new native source trace is claimed.

FVC's conditional-fiber coercivity acts on a COMMON SPATIAL field
theta(t,x). The paid native source work currently acts on other
fields. This note identifies the exact substitution required between
those statements. The residual is not a value mismatch alone.

## 1. Pointwise identity and the existing paid quantities

Write T_W=partial_t+W.grad_x and D_(Q_W)=T_W+L_(Q_W), with the
complete actual receiver row, its canonical drift, and every mark.
Let B(t,x,W) be a classical field and let theta(t,x) be spatial.
Put E=B-theta. Since L_(Q_W)theta=0, exactly

    T_W theta=D_(Q_W)B-T_W E-L_(Q_W)B
              =D_(Q_W)B-D_(Q_W)E.                    (FST1)

Consequently a source bound for D_QB plus a small source VALUE of E
does not yet give a source bound for D_Qtheta. It requires the full
derivative of E, or a legitimate signed replacement that pays it.

The relevant saved source statements have distinct scopes:

- EGR15 pays delta times the source integral of |D_QG| for the
  exponential same-law field G, at receiving measures whose stated
  near-bit value input holds. It does not pay the receiving L_QG
  or receiving Gamma_QG separately.
- BER11 pays the compensated source quantity D_QE_i+J_n(E_i) at
  classical control stages; BER12 is a one-sided tested inequality
  retaining favorable curvature. It is not an absolute source
  estimate for D_Qtheta or for each summand.
- For the velocity-regularized H_a, its fixed-scale source collision
  and derivative estimates are available, but its instantaneous
  source T_WH_a or D_QH_a is precisely the missing trace.

None of these statements controls D_Qtheta by identifying B and
theta only through their values. No such identification is present
in FVC's source coercivity corollary.

## 2. Product-parent bookkeeping exposes the exact spatial term

Let the actual parent population satisfy

    partial_t N_t=A_V^*N_t+S_t^par,
    A_V=V.grad_x+L_(Q_V),

and let its fixed product receiving family be

    mathcal B_t(dx,dV,dW,di)=N_t(dx,dV,di) eta(dW).   (FST2)

The exact full parent row remains at V. Let phi(t,x,W) be a fixed
smooth test independent of V, and suppose the integrals below are
finite. Define the value-only parent ledger

    P_phi(E)=[int N_t eta(dW)phi E]_a^b
               -int_a^b int mathcal B_t E T_Vphi dt
               -int_a^b int S_t^par eta(dW)phi E dt. (FST3)

The test can have compact time support, but then only the endpoint
part vanishes. The genuine parent-birth face remains when present.

For classical E, the parent Dynkin formula gives exactly

    int mathcal B phi T_W E
      +int mathcal B phi(V-W).grad_x E=P_phi(E).     (FST4)

All unlabelled integrals in this section include physical time.
Indeed T_VE=T_WE+(V-W).grad_x E. The receiving integral of phi E
is independent of V, so the parent collision acting on that integral
is exactly zero. There is no kernel-time derivative because eta is
fixed. This is the fixed-product specialization of the complete RTC
ledger, with its parent source retained.

Combining FST1 and FST4 yields the precise substitution formula

    int mathcal B phi T_W theta
       =int mathcal B phi D_(Q_W)B
          -int mathcal B phi L_(Q_W)B
          +int mathcal B phi(V-W).grad_x(B-theta)
          -P_phi(B-theta).                          (FST5)

Thus even when the value ledger P_phi is paid, the independent
remaining terms are the RECEIVER collision of B and the signed
parent/receiver spatial derivative of its mismatch with theta.
No source coefficient is changed from q_W to q_V in this identity.

For B=G, EGR supplies the first term at its exact delta-dependent
cost, while the second and third terms have not been paid by that
theorem. For B=H_a its fixed-scale collision is paid, but the first
term is not a known instantaneous source trace. Taking a velocity
regularization followed by a dynamic average does not identify these
two source fields or remove the third term.

Equation FST5 is a classical-stage identity. If a limiting B has
only an extended combined generator, the displayed separate source
terms are not thereby defined. One may use the identity at the
actual classical stages, or retain only a previously justified
combined weak trace and its complete limit ledger.

There is a further functional distinction. FVC requires the source
integral of |T_Wtheta|. A bound for FST5 with one smooth phi and
constants depending on its derivatives does not control that
absolute norm. Approximating sign(T_Wtheta) requires a uniform
test class or a separate total-variation estimate. The saved RTC
fixed-test estimate does not silently supply such uniformity.

## 3. Exact full-stable face diagnostic

Even zero value mismatch and zero receiving collision at a single
face do not justify the derivative substitution. This can be seen
inside the constant-row original stable kinetic equation, with all
marks retained.

In one dimension normalize the stable generator by

    L exp(i xi v)=-c_sigma |xi|^sigma exp(i xi v),
    0<sigma<2,       c_sigma>0.

For t<=0, h=-t, and integer N>=1, put

    B_N(t,x,v)=1/2
      +(1/2)exp[-c_sigma N^sigma h^(sigma+1)/(sigma+1)]
                                     sin(N(x+h v)),
    theta_N(t,x)=[1+sin(Nx)]/2.                     (FST6)

This is the bounded classical backward harmonic extension of the
spatial terminal value: direct differentiation gives

    (partial_t+v.partial_x+L)B_N=0 for t<0.          (FST7)

The full stable Fourier multiplier supplies the last term; no
finite-annulus or small-mark replacement is used. The left time
derivative and velocity collision extend to the terminal face.
At t=0,

    B_N=theta_N,        L B_N=0,        Gamma_L B_N=0,
    D B_N=0,
    partial_t B_N=-(N v/2)cos(Nx),
    D theta_N=(N v/2)cos(Nx).                       (FST8)

For any fixed product face with x uniform on one period [0,2pi)
and a velocity probability eta with 0<E_eta|V|<infinity,

    E_face |B_N-theta_N|=0,
    E_face |D B_N|=0,
    E_face Gamma_L B_N=0,
    E_face |D theta_N|=N E_eta|V|/pi.               (FST9)

The last equality uses the period average of |cos|, namely 2/pi.
The missing derivative is precisely
D(B_N-theta_N)=-D theta_N at the face. All fields are bounded;
the full generator trace differs because the temporal derivatives
do not agree, even though the values and velocity derivatives do.

This diagnostic is an instantaneous terminal face, not the native
prereward source chronology. It neither refutes a quantitative
estimate using that additional chronology nor constructs a target
counterexample. It disproves only a substitution principle based on
face value agreement and the listed generator/square data alone.

## Exact dependencies and remaining research action

- FVC v1: `51672f7ed7c6f88610ddb4c0b660290f45356397`.
- EGR v1: `56ddb7ee761b624b06bf5d1f059e15b685faab4e`.
- BER v1: `a415e483b57b8bf4e1ccfda5c5bce4915054e92a`.
- RTC v2: `ec6712b02bd0f94f0a9b5f770a103e21e443eff4`.

Root requested this check after FVC. The exact additional obligation
is a native estimate for the remaining FST5 receiver collision and
signed mismatch transport, or a combined source identity that pays
them without splitting. A fixed-test estimate must also be strong
enough for the intended absolute or signed coercivity use. Joint
posterior spread is neither asserted necessary nor used to replace
any of these field and chronology obligations.
