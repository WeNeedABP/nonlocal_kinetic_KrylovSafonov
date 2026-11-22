# Gaussian conditional means and the exact affine transport correction

Date: 22 November 2026. Author: /root/contact_envelope.
Identifier: **GAP35-contact**.
Status: exact auxiliary identities and a full-tail legality diagnostic. The horizontal current is not paid by this note; the authoritative target remains open.

## 1. Same original prior and the proposed correction

Fix a positive Gaussian velocity radius r, retain the exact base (t,x), and observe y=V+rZ. Let mu_i(t,dx,dV), i=0,1, be the two original coloured measures. All identities below are first asserted for smooth compactly supported spatial densities, bounded original velocities, and strictly positive conditional velocity covariance. Spatial cutoffs and positive covariance regularization give their respective local or limiting versions whenever the displayed terms are integrable. No spatial observation, replacement prior, or derivative of an original collision row is introduced.

Write

    u_i(t,x,y)=int g_r(y-V) mu_i(t,x,dV),
    u=u_0+u_1, p=u_1/u, U=p(1-p),
    m=E[V|t,x,y], A=V-m,
    Sigma=E[A tensor A|t,x,y],
    c=E[(I-p)A|t,x,y].                              (A1)

Here and throughout, conditional expectations use the SAME Gaussian observation. Gaussian differentiation gives exactly

    m=y+r^2 D_y log u,
    D_y m=Sigma/r^2 >=0,
    c=r^2 D_y p.                                   (A2)

The first derivative matrix in A2 is symmetric positive semidefinite. This is a conditional covariance identity, not a lower ellipticity bound.

Put

    b=Sigma^(-1)c,
    F=p+b dot (V-m), e=I-F,
    R=E[e^2|t,x,y], J=c^T Sigma^(-1)c.              (A3)

The affine normal equations are E e=0 and E(eA)=0. Therefore

    R=U-J >=0,             0<=J<=U.                 (A4)

For a singular covariance, c is in its range and the Moore--Penrose inverse gives the same projection and A4. Differentiation of that singular parametrization is not asserted without a separate regularity argument.

If the original bit is the exact native classifier and its full first receiving variation is D_X, GSV35 and GLM35 immediately imply

    int_0^infinity r^(-sigma) int u J dx dy dr/r
      <= int_0^infinity r^(-sigma) B_r dr/r
      <= C D_X.                                    (A5)

For a spacetime prior, the same statement includes the actual time occupation in both sides. A5 does not identify traces at arbitrary physical times with that occupation bound.

## 2. Exact physical transport identity

In this section isolate the transport part

    partial_t mu_i + div_x(V mu_i)=0.              (A6)

Additional collision and source terms have their own envelope pairings; they are not suppressed in a full application.

Let B=int uU, Jtot=int uJ, and Rtot=int uR=B-Jtot. Envelope differentiation at the CURRENT conditional scalar or affine optimizer, followed by integration by parts in x, gives

    B' = -2 int u c dot D_x p,                     (A7)

    Rtot' = -2 int u H : D_x b,
    H=E[e A tensor A|t,x,y].                       (A8)

The convention in A8 is
H:D_x b=sum_(j,k) H_(jk) partial_(x_j) b_k.
For example,

    Rtot'=int (partial_t mu) g_r e^2
         =-2 int mu g_r e V dot D_x F.

The constant and linear conditional normal equations remove all terms except A8. There is no coefficient derivative in this computation.

Consequently the raw Gaussian mixed current has the exact decomposition

    -2 r^2 int u D_y p dot D_x p
       = Jtot' -2 int u H:D_x b.                   (A9)

Thus the bounded correction Jtot removes the scalar mixed current only at the price of the actual affine pressure. Its time derivative cannot be discarded merely because A5 controls its time occupation.

## 3. Gaussian differentiation identifies the remaining pressure

For a latent quantity independent of the observation y, its conditional score is A/r^2. Differentiating the affine normal equations therefore yields

    partial_(y_j) b
          =r^(-2) Sigma^(-1) E[e A A_j],           (A10)

or, with the indicated matrix convention,

    H_(kj)=r^2 (Sigma partial_(y_j)b)_k.            (A11)

Substitution in A8 gives

    Rtot'=-2 r^2 int u sum_j
             (partial_(y_j)b)^T Sigma
                        (partial_(x_j)b).          (A12)

The monotonicity D_y m>=0 has changed the metric to the actual conditional covariance; it has not made the mixed x,y form nonnegative. In particular no bound for D_x b follows from A2.

At fixed bounded source velocities |V|<=R_v, the projection/Bessel inequality gives the useful but limited estimate

    sum_j (E[e A A_j])^T Sigma^(-1) E[e A A_j]
        <= E[e^2 |A|^2] <=4 R_v^2 R.               (A13)

Hence

    int u sum_j (partial_(y_j)b)^T Sigma
                        (partial_(y_j)b)
           <=4 R_v^2 r^(-4) B.                    (A14)

In particular A5 pays A14 with critical weight r^(4-sigma). This is a vertical derivative estimate with its literal velocity-radius and scale factors. It supplies neither the horizontal derivative in A12 nor a uniform inverse-covariance estimate.

The independent smooth shear diagnostic being developed by /root/proof_challenge tests exactly A12: conditional mean monotonicity and every velocity-only observation budget can remain unchanged while the signed spatial pressure is arbitrarily large. That statement is not needed for A1--A14 and is not assumed here before its separate audit.

## 4. A full receiving-tail legality warning

The original bounded binary entropy and A4 do NOT imply that the affine envelope first variation is a bounded full-tail test. The issue is literal even in one velocity dimension.

Take equal original masses at V=-1,I=0 and V=1,I=1, at one fixed base. For every Gaussian output, the current affine optimizer is

    F(V)=(V+1)/2,        e=0 on both original atoms.

Thus Rtot=0. After an original velocity jump w, however, the immutable bit is unchanged and

    e_receiver=I-F(V+w)=-w/2.

The full collision envelope pairing, after integrating the Gaussian output, contains

    (1/4) int w^2 q(w)|w|^(-1-sigma) dw=infinity
                     for every 0<sigma<2.          (A15)

There is no contradiction: adding an arbitrarily small full stable collision changes the admissibility of this unbounded affine test. One cannot use finite risk at the original prior to justify its full generator pairing.

A stopped bounded-velocity law may cancel this incoming term against its TRUE receiver removal. That cancellation must occur before assigning separate absolute or finite values to the two terms. Alternatively a bounded predictor or an actual high-moment tilted law can provide a legal different functional, but then its exact collision and source terms must be reconstructed. This note does not make such a replacement.

## 5. Exact ancestry and remaining mathematical obligation

The following complete antecedents were read before this derivation:

* ARS26 v2, research/2026-11-16-evening-continuation/notes/native_affine_regression_scores_and_weighted_pressure_remainder.md, exact 1d6a1b228045c2575974a15936762c43e79e1c7d, already proves the general conditional affine projection-score identity and retains the weighted physical pressure. A10 is its Gaussian velocity-score specialization, with the unchanged original base retained.
* BVG34, research/2026-11-20-duality-regularisation/notes/duality_broad_velocity_gaussian_transport_balance.md, exact a92df6658c3a6cf28499f95491e23d7913cb5b7a, gives the fixed-shape broad-Gaussian transport determinant obstruction.
* GTO, research/2026-11-08-endpoint-communication/notes/gaussian_transport_covariance_order_and_score_barrier.md, exact 292a7918331e7506a0f2acca2da6bcd88c4a6a4c, proves that a universally favorable covariance path cannot widen the invariant spatial direction from a pure velocity face.
* SSB, research/2026-11-08-endpoint-communication/notes/transport_compatible_shear_and_velocity_score_barrier.md, exact fd2f0be8d07c8838e725963d479cd1e592a0636c, identifies the surviving physical vertical score under the commuting rank-one shear.
* Current GSV35 and GLM35 supply the exact original-carrier all-scale bounds used only in A5 and A14.

The substantive current interface is A9--A12, not a new generic regression theorem. A successful use must pay the SIGNED affine pressure by the global native equation or actual chronology while keeping every collision/source/removal pairing legal. Pure covariance monotonicity and velocity-only observation estimates do not complete that payment.
