# Even refreshed risk: native faces and a complete transport ledger

Date: 2026-11-09 UTC. Author: native_regularization.
Abbreviation: **ERN**.
Status: **proved auxiliary ledger and native faces; transport estimate open**.

This combines EPR/SRK with RPT for the EVEN product/reflected gain.
The gain's incoming collision and its receiving reference collision
are both relatively bounded by its own risk. A direct single-channel
comparison pays the extra vertical fine observation. No two-jump
receiving trace, replacement law, or new first-source selection is
used. The remaining action is a combined transport term.

## 1. The same actual cohort and one fixed even gain

Use the actual DCA cohort \(M_c(ds,dx,dv,di)\), with the observed original
birth time \(s\), original immutable tag, and \(0\le c\le A\),
\(b+A<T\). Retain DCA9:
\[
 r(M_c)\le4D,\qquad
 \int_0^A\int M_c q
       |b^{\rm tr}(c,z+(0,w))-b(c,z)|^2\nu(dw)\,dc\le D.
 \tag{ERN1}
\]
Here \(b\) is the cohort's own ordinary posterior and
\(b^{\rm tr}\) its actual receiving version. True-exit allowances
remain in \(D\).

Take SRK's natural \(r(v)=c\langle v\rangle^{-d-\sigma}\),
positive global \(\kappa(v)=\varepsilon_s r(v)\), and
\[
 K(v,y)=\tfrac12[K_+(v,y)+K_-(v,y)]
       =\frac{\kappa(v)}2[r(y)+r(2v-y)],\qquad
 JF(x,v)=\int K(v,y)F(x,y)\,dy.
 \tag{ERN2}
\]
Choose \(\varepsilon_s>0\) as in SRK3--4, so \(K(v,v+w)dw\)
is an actual subchannel of the full row and leaves the original
\(A_0\) margin. Its total rate is \(\kappa(v)\). It is not
subtracted twice from any other ledger.

Let
\[
 N_c=M_cJ,\quad Q(c,\tau)=N_cC_\tau,\quad
 R(c,\tau)=r(Q(c,\tau)),
 \tag{ERN3}
\]
where \(C_\tau\) is DCA's transported kinetic copy with a fixed
FAST observation Student \(r_H\). Choose its tail exponent at
least \(d+\sigma\) and with a finite \(1+\beta\) moment, as in
ASC; both requirements can be imposed simultaneously.

## 2. Both collision actions are relative to the new risk

SRK9 gives, in the STARTING variable \(v\),
\[
 |L_q^vK(v,y)|\le C K(v,y).
 \tag{ERN4}
\]
In the RECEIVING variable \(y\), each summand of \(K\) is a
translated natural Student. Its complete centered generator
therefore satisfies
\[
 \int|\delta_w^{2,y}K(v,y)|\,\nu(dw)\le C K(v,y).
 \tag{ERN5}
\]
Both constants are structural for the fixed source. Neither
bound differentiates the physical row, and ERN4 is not an
assertion about \(JL_q\).

For each color define phase measures
\[
 \begin{split}
 \mathcal F_{c,i}(ds,dx,dy)
     &=\int v\,K(v,y)M_{c,i}(ds,dx,dv)\,dy,\\
 \mathcal G_{c,i}(ds,dx,dy)
     &=\int (L_q^vK)(s+c,x,v,y)
                        M_{c,i}(ds,dx,dv)\,dy.
 \end{split}
 \tag{ERN6}
\]
The source velocity appears in \(\mathcal F\), not the receiving
velocity. Its total variation is finite:
\[
 \|\mathcal F_{c,i}\|
 \le\int |v|\kappa(v)M_{c,i}\le C M_{c,i}(1).
\]
The last bound holds for every \(d\ge1,\sigma>0\), because
\(d+\sigma>1\). Also \(|\mathcal G_{c,i}|\le C N_{c,i}\).

Testing the original actual kinetic equation with \(J\) of a
compact spatial test gives
\[
 \partial_cN_{c,i}
     =-\operatorname{div}_x\mathcal F_{c,i}
        +\mathcal G_{c,i}.
 \tag{ERN7}
\]
The source row remains the original full row in this identity.
After the positive copy,
\[
 \partial_c Q_i=-\operatorname{div}_x(\mathcal F_{c,i}*C_\tau)
                      +\mathcal G_{c,i}*C_\tau,\qquad
 \partial_\tau Q_i=N_{c,i}*j_\tau+A_0L_\nu Q_i.
 \tag{ERN8}
\]
All displayed derivatives are \(L^1\) on positive-copy strips:
\(\mathcal F\) has finite variation, \(\nabla_x k_\tau\in L^1\),
and ASC gives \(j_\tau\in L^1\). No actual or receiving first
moment is inserted.

With \(u=\operatorname{post}(Q)\), set
\[
 \mathcal T_{\rm even}
 =\sum_i\int(i-u)^2
       [N_{c,i}*j_\tau
           +\operatorname{div}_x(\mathcal F_{c,i}*C_\tau)].
 \tag{ERN9}
\]
The perspective chain rule gives the complete identity
\[
 (\partial_\tau-\partial_c)R
  =\mathcal T_{\rm even}+A_0D_\nu(Q)
             -\mathcal L_u(\mathcal G_c*C_\tau).
 \tag{ERN10}
\]
ERN4--5 imply
\[
 0\le D_\nu(Q)\le C R,\qquad
 |\mathcal L_u(\mathcal G_c*C_\tau)|\le C R,
\]
and hence
\[
 \boxed{\quad
 |(\partial_\tau-\partial_c)R-\mathcal T_{\rm even}|
 \le C R.
 \quad}
 \tag{ERN11}
\]
The proof of the reference term is exactly RPT's finite-annulus
Dirichlet identity, followed by the absolute centered-difference
domination ERN5. All receiving tails are retained.

## 3. The vertical fine observation is paid by the same channel

Define the finite receiving kernel after the observation Student:
\[
 K_H(v,y)=\int K(v,z)r_H(y-z)\,dz.
\]
Because the FAST \(r_H\) obeys \(r_H\le C_H r\) and the natural
Student satisfies \(r*r\le C r\), one has
\[
 \boxed{\quad K_H(v,y)\le C_H'K(v,y).\quad}
 \tag{ERN12}
\]
Its mass is still exactly \(\kappa(v)\). This is a pointwise
comparison of kernels, not an identification of two actual
successive jumps.

The candidate estimator \(b^{\rm tr}(c,s,x,y)\) is legal on
\(M_cK_H\), since ERN12 makes that receiving measure absolutely
continuous with respect to the actual single channel \(M_cK\).
Condition first on the incoming actual state and tag. The
conditional mean is \(b(c,s,x,v)\), so orthogonality gives
\[
 \begin{split}
 r(N_cV_H)
 &\le r(M_c\kappa)
       +\int M_c(ds,dx,dv)K_H(v,y)
            |b^{\rm tr}(c,s,x,y)-b(c,s,x,v)|^2\,dy\\
 &\le\|\kappa\|_\infty r(M_c)+C_H'D_J(c),
 \end{split}
 \tag{ERN13}
\]
where \(D_J(c)\) is the actual receiving energy of the ONE
gain channel \(K\). ERN1 and its genuine domination imply
\(\int_0^A D_J(c)\,dc\le D\).

Thus, for the fixed total-age interval \(L\in[L_0,2L_0]\),
\(2L_0\le A\),
\[
 \int_{L_0}^{2L_0}r(N_LV_H)\,dL
 \le4\|\kappa\|_\infty L_0D+C_H'D.
 \tag{ERN14}
\]
This is a count-free native estimate. It uses the same original
cohort and a single actually dominated receiving channel.

Along \(c=L-\tau\), actual stochastic continuity, bounded
continuity of \(\kappa\), continuous translation of the fixed
receiver, and bounded-continuous estimator approximation give
\[
 \limsup_{\tau\downarrow0}R(L-\tau,\tau)
            \le r(N_LV_H)
 \tag{ERN15}
\]
for almost every relevant \(L\). Unlike RPT's pure product
source, the posterior of \(N_L\) need not be spatial. ERN12--14,
not an assertion that the vertical observation preserves it,
pay this fine face.

## 4. The product half supplies the coarse face

At original age zero, DCA's birth measure is
\(B_{s,i}=m_{s,i}^0(dx)r_0(v)dv\). The product half of \(B_sJ\)
is
\[
 \frac{\varepsilon_s}2
     \left(\int r_0(v)r(v)\,dv\right)m_{s,i}^0(dx)r(y)dy.
 \tag{ERN16}
\]
Its coefficient is fixed and strictly positive. The full
refreshed measure dominates this half separately for each
color. Homogeneous Bayes risk is monotone under addition of
a colored positive measure (equivalently, it is homogeneous
and concave). The positive-copy compact-output argument in
DCA, applied to the fixed natural receiver, therefore gives
\[
 r((BJ)C_L)\ge c_{\rm even}>0,
                  \qquad L_0\le L\le2L_0.
 \tag{ERN17}
\]
The per-color birth condition holds on the same observed
birth strip; an uncolored total mass is not substituted.

As \(c=L-\tau\downarrow0\), true source right continuity,
bounded \(\kappa\), and positive-copy \(L^1\) translation
continuity give the corresponding coarse risk limit.
All physical times remain below the same true cap. No exit
is suppressed and no source-time derivative is needed.

## 5. What the pairing adds, and what remains open

The new functional has both native/structural faces and the
relative full-collision estimate ERN11. A bound of its SAME
combined transport action by an integrable structural clock
times \(R\), plus a vanishing native integrated error, would
close the DCA averaged Gronwall argument for this functional.
Such a bound has not been proved here.

For \(\sigma>1\), the centered natural receiver has a first
moment and the paired gain satisfies
\[
 \int yK(v,y)\,dy=v\kappa(v).
 \tag{ERN18}
\]
Thus its receiving first moment equals the incoming weighted
velocity. This does not identify the full phase flux
\(\mathcal F_c\) with \(yN_c\). Nor does it sign ERN9.
For \(\sigma\le1\), the proof above uses the combined
\(L^1\) expression and makes no absolute mean-velocity claim.

In particular, one cannot replace ERN9 by a zero mean
transport error: a centered refresh followed by free flight
can increase spatial uncertainty. The reflected channel
adds a concrete centered source structure, while the
unpaid temporal/spatial estimate remains explicit.

## Exact provenance

- SRK, natural_student_reflected_kernel_collision_bound.md,
  d436e6f147bc89ef977885ed574c64fdc2d9f424.
- SRK audit, coefficient_audit_natural_reflected_source_kernel.md,
  112600f9e40a5c0632360430c5e28a361697fb75.
- RPT, refreshed_product_risk_relative_collision_and_transport_ledger.md,
  5aacd0b9148bc27869f1a364911f2effb49a4aeb.
- RPT audit, native_audit_refreshed_product_risk.md,
  3637061424e3d03b9d75c192cb5279fc5689d13f.
- EPR, even_product_reflected_reservation_and_exact_residual.md,
  ac92baa3792b74c72cb6eef8a5e37e0cb50832c6.
- DCA, deterministic_first_source_ages_and_paid_copy_faces.md,
  e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646.
- ASC, all_order_signed_copy_commutator_and_gamma_two_entropy.md,
  3507c1c689110942907dffb21754f356616a8fe1.

The parent proposed the natural reflected-kernel continuation.
This author and coefficient_potential independently derived
the paired-risk consequence after SRK. Coefficient_potential
supplied the sharper ERN12 comparison with the original pair
channel, replacing the unnecessary interpretation as a
separate composed subchannel. The transport sign limitation
was explicitly emphasized by the parent.

