# SBC35 — A strict reference floor pays full contact curvature and transport

20 November 2026. Author: `/root/original_law`, following `/root`'s strict-floor
refinement. **Written auxiliary theorem; independent review requested.**

This retains three favorable terms in the exact full-phase envelope
comparison. A reference multiplier ell strictly below the original lower
bound lambda pays the ENTIRE negative curvature at actual contacts. The
deficit estimate pays its positive curvature. The same reference/contact
experiment consequently controls the full absolute curvature of the
original exponential feature, its material derivative, and, on a genuine
positive subcarrier, the original height. No original-law estimate is
transferred to this experiment without proof.

Complete inputs read: ECR35 `932eab201fe6a245074b3dbfcb6f5496917ce173`, DCP35
`271ca78869e7893ef6941388e94f48e041c06dee`, RCH35
`95081ce2870df75dfa007ca4adc87be926b4dd1c`, and ZBU32
`13364903477669cc33c67f721b252a011b191c57`. ECR's classical calculus,
attained legal contacts, original full receiving values, Borel selection,
and true stopping/exit conventions are retained.

## 1. Exact source and reference experiment

Let 0<f<=1 be the ORIGINAL bounded feature, and let

    Gamma=conv(q-fhat),     U=q-Gamma,     H=1-U,
    q=z^T Q(t)z/2,         Q=epsilon c Qbar,

with the transported positive Qbar of ECR. At every legal original source,
assume the pointwise inequality

    Yf <= L_k f + epsilon A0 - B_f,     B_f>=0,
    lambda<=k(t,z,w)<=Lambda,          k(t,z,w)=k(t,z,-w).    (S1)

The auxiliary fhat is ECR's legal majorant only; every receiving gap below
uses f. Choose once

    0<ell<lambda; for example ell=lambda/2.                  (S2)

Run DCP's constant-ell BACKWARD reference with spacetime generator
`-Y+L_ell`, from a point with H<=epsilon C0. Stop at the declared true sender
exit and bottom time face. Its actual terminal H, including velocity-jump
exits, remains in every estimate. No new exit convention is used.

At each live sender z choose its attained active contact representation
`z=sum theta_i a_i`. Write h_i=1-f(a_i), and let all quantities below retain
this SAME reference-to-contact coupling. Put `nu(dw)=|w|^(-d-sigma)dw`,
`a=sigma/2 in (0,1)`, and `S(t)=||Q_vv(t)||`.

## 2. Three nonnegative terms in the exact collision identity

At a genuine contact a_i define

    D_i = integral (U-f)(a_i+(0,w)) k_i(w) nu(dw),
    N_i = (1/2) integral (k_i(w)-ell) (delta_w^2 U(a_i))_- nu(dw),
    P_i = (1/2) integral (k_i(w)-ell) (delta_w^2 U(a_i))_+ nu(dw).

Here `r_- = max(-r,0)`. Define their contact averages D,N,P, the average
`B=sum theta_i B_f(a_i)`, and the Jensen collision gap

    J=(ell/2) integral [delta_w^2 U(z)
                         -sum theta_i delta_w^2 U(a_i)] nu(dw). (S3)

All these integrals are finite at a finite classical stage. ECR's shifted
contact comparison makes J>=0; D,N,P,B are nonnegative by definition.
The original even rows give the EXACT identity

    sum theta_i L_(k_i) f(a_i)
              =L_ell U(z)-J+P-N-D.                        (S4)

Indeed `L_k f(a_i)=L_k U(a_i)-D_i`, and splitting `k_i-ell` into its action
on the two signs of `delta^2 U` leaves (S4). No coefficient is moved from
source to receiver.

ECR's material identity now yields

    YU <= L_ell U + epsilon A0 + P -(D+J+N+B).               (S5)

The important lower bound is

    N >= ((lambda-ell)/2) sum theta_i
                              integral (delta_w^2 U(a_i))_- nu(dw). (S6)

It would be lost if the reference multiplier were taken equal to lambda.

## 3. The same deficit comparison pays all three terms

DCP's full-receiver estimate remains unchanged:

    integral (delta_w^2 U(a_i))_+ nu(dw)
          <=C_(d,sigma) S(t)^a h_i^(1-a),
    sum theta_i h_i<=H(z).

Hence

    P<=C (Lambda-ell) S(t)^a H(z)^(1-a).                    (S7)

Let m(r)=E H(R_(r wedge tau)), and let

    K(r)=E integral_0^(r wedge tau) [D+J+N+B](R_u)du.

The full stopped Dynkin calculation in DCP, with its actual exterior
compensation, gives

    m(r)+K(r)
      <=epsilon C0+epsilon A0 r
        +C(Lambda-ell) integral_0^r S(t0-u)^a m(u)^(1-a)du.

Applying exactly the displayed Bihari proof of DCP gives

    sup_(r<=T) m(r)+K(T) <= C_* epsilon,                    (S8)

where C_* depends on the declared structural tuple, c,Qbar,T, entrance and
source constants, and geometry, but not epsilon or the classical stage.
One may use the DCP expression with contrast `Lambda-ell` in place of
`Lambda-lambda`. Its loss when ell is made small is real and retained.

The SAME calculation also bounds the integrated positive curvature:

    E integral_live sum theta_i integral
                         (delta_w^2 U(a_i))_+ nu(dw)du
      <=C integral_0^T S(t0-u)^a m(u)^(1-a)du
      <=C epsilon.                                         (S9)

Since S=epsilon c ||Qbar_vv||, its epsilon powers add to one. Combining
S6, S8 and S9 proves the full all-mark contact estimate

    E integral_live sum theta_i integral
                                  |delta_w^2 U(a_i)|nu(dw)du
                                                    <= C epsilon. (S10)

This includes the negative curvature; it is not only a bound for a stable
generator after cancellation.

At a contact R=U-f is nonnegative and R(a_i)=0. Thus

    |delta_w^2 f(a_i)|
       <=|delta_w^2 U(a_i)|+R(a_i+(0,w))+R(a_i-(0,w)).

Evenness and k_i>=lambda make the integral of the last two terms at most
2D_i/lambda. Therefore

    E integral_live sum theta_i integral
                                  |delta_w^2 f(a_i)|nu(dw)du
                                                    <= C epsilon. (S11)

Every true receiver is retained in S10--11. Neither RCH's pointwise-density
argument nor a compact receiver floor is needed for these two estimates.

## 4. Exact exponential source gives absolute material transport

Suppose f comes from a nonnegative original height F by

    f=exp(-epsilon F/2),
    |(Y_original+L_k)F|<=Astar,                              (S12)

and use the explicit time reversal relating Y to Y_original as in ACH/RCH.
Put `A_F=(Y_original+L_k)F`. At the corresponding forward source the chain
identity is

    (Y-L_k)f=(epsilon f/2) A_F-B_f,
    B_f=integral b_f(w) k(w)nu(dw),
    b_f(w)=f(a+(0,w))-f(a)
                    +(epsilon f(a)/2)[F(a+(0,w))-F(a)]>=0.  (S13)

The favorable B_f is precisely the one retained in S1. It is finite at the
classical stage: its small-mark remainder is quadratic and F has the stated
full stable-integrable receiving growth. From S11, S13 and S8,

    E integral_live sum theta_i |Yf(a_i)|du <= C epsilon.     (S14)

The ABSOLUTE bound in S12 is needed for this conclusion. A one-sided source
inequality alone does not give absolute material transport. For literal
ZBU heights the absolute bound follows from its absolute W-source error,
the absolute original barrier bounds and the full cutoff error; it is not
inferred just from the one-sided way ZBU7 was displayed.

## 5. A positive good-feature subcarrier has full original-height estimates

Fix 0<c0<1. Retain the actual contacts with f(a_i)>=c0; denote this positive
restriction of the coupling by pi_good. It is a restriction of the SAME
coupling, not a different controlled law. Since `sum theta_i(1-f(a_i))<=H`,

    (total deleted contact occupation) <= C epsilon/(1-c0),
    integral F dpi_good <= (2/(epsilon c0)) integral(1-f)dpi
                                                       <= C. (S15)

There is an exact full-tail inverse-chain estimate requiring a floor ONLY
at the source, not at its receivers. Adding S13's mark remainder at w and
-w gives

    (epsilon f(a)/2) delta_w^2 F(a)
                     =b_f(w)+b_f(-w)-delta_w^2 f(a).

Consequently, on pi_good,

    integral |delta_w^2 F(a)|nu(dw)
      <= (2/(epsilon c0)) [integral |delta_w^2 f(a)|nu(dw)
                                                   +2 B_f(a)/lambda].

Using S8 and S11 proves

    integral dpi_good integral |delta_w^2 F(a)|nu(dw) <= C,
    integral |Y_original F| dpi_good <= C.                  (S16)

The second line follows from S12 and the first, with the original upper
row Lambda. In particular no exponential lower bound at every far receiver
has been inserted. This is a full ORIGINAL-height resource on these actual
selected contacts.

### Ordinary receiving averages as a direct consequence

For a source a=(x,v) with |v|<=V and u in B_R, nonnegativity of F gives

    F(x,u)<=F(x,u)+F(x,2v-u)
             =delta_(u-v)^2 F(x,v)+2F(x,v).

Integrate in u. Since |u-v|<=R+V,

    integral_(B_R) F(x,u)du
      <=(R+V)^(d+sigma) integral |delta_w^2 F(x,v)|nu(dw)
                                               +2|B_R|F(x,v). (S17)

Thus S15--16 directly prove a structural full receiver-height budget on
the good contacts with bounded source velocity. This is the one-centre
receiving argument, now on the newly constructed reference/contact law.
The bad-feature and source-velocity exclusions remain explicit.

For a bounded reference sender domain, DCP's genuine displacement moment
allows the source-velocity tail of the contact coupling to be made small
by a fixed V; it does not turn the contact position marginal into a density.

## 6. Literal native profile and remaining obligation

Use ZBU's h_i,j without another law's coercive P, with epsilon=alpha. After
fixing alpha,c,Qbar and the complete contact radius, choose j so every
contact is an original legal source and all displayed classical errors are
small. The uniform absolute upper source required in S12 is then available.
On the good selected-contact subcarrier, the literal identity

    alpha h_i,j=i+(1-2i)W_j+G_i+E_j

and ZBU's full barrier/cutoff estimates give

    integral dpi_good [integral |delta_w^2 W_j|nu(dw)+|T W_j|]
                                                   <= C alpha+o_stage. (S18)

This is analogous in strength to ZBU11, but belongs to the CONSTANT-reference
full-phase contact experiment constructed here. It is not a claim that the
raw profile has the same budget at the reference CENTER or on an original
prefix law. Its exact law and stage order are part of the statement.

The common-contact receiver resource and full material/curvature budget
provide a concrete interface for a kinetic regularisation or canonical
dynamic contact construction. They still do not imply that contact points
follow kinetic paths. CST35's smooth active-selection diagnostic retains
bounded source/curvature resources while permitting arbitrary contact
reselection. A normal-image theorem, or a specified contact selection with
its complete transport/reselection current paid, remains necessary.
